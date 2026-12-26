"""
Pola Arsitektur: Antrean Notifikasi Asinkron (NotificationQueueBroker & NotificationWorker)
Memisahkan proses pencatatan tiket dari pengiriman Email/WhatsApp eksternal dengan
kebijakan percobaan ulang otomatis maksimal 3 kali (retry <= 3x) dan Dead-Letter Queue (ADR-003).
"""

import queue
import threading
import time
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class GatewayDeliveryError(RuntimeError):
    """Kesalahan pengiriman pada layanan notifikasi eksternal (Email/WA)."""


class ExternalNotificationGateway:
    """
    Adaptor simulasi gateway Email/WhatsApp eksternal.
    Mendukung mode:
    - 'normal'      : cepat dan selalu berhasil
    - 'slow'        : lambat (delay_sec per kirim), namun berhasil
    - 'always_fail' : selalu gagal timeout (untuk menguji retry <= 3x -> DLQ)
    - 'mixed_fault' : lambat + gagal permanen jika event ditandai simulate_fail=True
    """

    def __init__(self, mode: str = "normal", delaySec: float = 0.0) -> None:
        self.mode = mode
        self.delay_sec = delaySec

    def configure(self, mode: str, delaySec: float = 0.0) -> None:
        self.mode = mode
        self.delay_sec = delaySec

    def send(
        self, channel: str, target: str, message: str, simulateFail: bool = False
    ) -> bool:
        if self.delay_sec > 0:
            time.sleep(self.delay_sec)

        if self.mode == "always_fail" or (self.mode == "mixed_fault" and simulateFail):
            raise GatewayDeliveryError(
                f"Gateway {channel} timeout/503 saat mengirim ke '{target}'."
            )
        return True


class NotificationQueueBroker:
    """Broker antrean pesan in-memory thread-safe beserta Dead-Letter Queue (DLQ)."""

    def __init__(self) -> None:
        self._queue: "queue.Queue[Dict[str, Any]]" = queue.Queue()
        self._lock = threading.Lock()
        self._delivered: List[Dict[str, Any]] = []
        self._dlq: List[Dict[str, Any]] = []
        self._attempt_logs: List[Dict[str, Any]] = []

    def enqueue(self, event: Dict[str, Any]) -> str:
        msg_id = f"MSG-{uuid.uuid4().hex[:10].upper()}"
        payload = {
            "message_id": msg_id,
            "ticket_code": event["ticket_code"],
            "channel": event.get("channel", "Email/WhatsApp"),
            "target": event["target"],
            "message": event["message"],
            "simulate_fail": bool(event.get("simulate_fail", False)),
            "enqueued_at": datetime.now(timezone.utc).isoformat(),
        }
        self._queue.put(payload)
        return msg_id

    def dequeue(self, timeout: float = 0.05) -> Optional[Dict[str, Any]]:
        try:
            return self._queue.get(timeout=timeout)
        except queue.Empty:
            return None

    def markTaskDone(self) -> None:
        self._queue.task_done()

    def recordAttempt(self, msgId: str, ticketCode: str, attempt: int, status: str) -> None:
        with self._lock:
            self._attempt_logs.append(
                {
                    "message_id": msgId,
                    "ticket_code": ticketCode,
                    "attempt": attempt,
                    "status": status,
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                }
            )

    def recordDelivered(self, msg: Dict[str, Any], attempts: int) -> None:
        with self._lock:
            entry = dict(msg)
            entry["attempts"] = attempts
            entry["status"] = "DELIVERED"
            self._delivered.append(entry)

    def moveToDlq(self, msg: Dict[str, Any], attempts: int, reason: str) -> None:
        with self._lock:
            entry = dict(msg)
            entry["attempts"] = attempts
            entry["status"] = "FAILED_DLQ"
            entry["last_error"] = reason
            self._dlq.append(entry)

    def pendingCount(self) -> int:
        return self._queue.qsize()

    def waitUntilDrained(self, timeoutSec: float = 30.0) -> bool:
        deadline = time.perf_counter() + timeoutSec
        while time.perf_counter() < deadline:
            if self._queue.unfinished_tasks == 0:
                return True
            time.sleep(0.02)
        return self._queue.unfinished_tasks == 0

    def getStats(self) -> Dict[str, Any]:
        with self._lock:
            return {
                "pending": self._queue.qsize(),
                "delivered_count": len(self._delivered),
                "dlq_count": len(self._dlq),
                "total_attempt_logs": len(self._attempt_logs),
                "dlq_items": list(self._dlq),
                "attempt_logs": list(self._attempt_logs),
            }


class NotificationWorker:
    """
    Pekerja latar belakang (Consumer) yang memproses antrean notifikasi
    dengan retry otomatis maksimal 3 kali (retry <= 3x) sebelum masuk DLQ.
    """

    MAX_RETRIES: int = 3

    def __init__(
        self,
        broker: NotificationQueueBroker,
        gateway: ExternalNotificationGateway,
        backoffBaseSec: float = 0.01,
        concurrency: int = 4,
    ) -> None:
        self._broker = broker
        self._gateway = gateway
        self._backoff_base = backoffBaseSec
        self._concurrency = max(1, concurrency)
        self._stop_event = threading.Event()
        self._threads: List[threading.Thread] = []

    def processNext(self, timeout: float = 0.05) -> Optional[Dict[str, Any]]:
        msg = self._broker.dequeue(timeout=timeout)
        if msg is None:
            return None

        last_err = ""
        try:
            for attempt in range(1, self.MAX_RETRIES + 1):
                try:
                    self._gateway.send(
                        channel=msg["channel"],
                        target=msg["target"],
                        message=msg["message"],
                        simulateFail=msg.get("simulate_fail", False),
                    )
                    self._broker.recordAttempt(
                        msg["message_id"], msg["ticket_code"], attempt, "SUCCESS"
                    )
                    self._broker.recordDelivered(msg, attempts=attempt)
                    return {"ticket_code": msg["ticket_code"], "status": "DELIVERED", "attempts": attempt}
                except GatewayDeliveryError as exc:
                    last_err = str(exc)
                    self._broker.recordAttempt(
                        msg["message_id"], msg["ticket_code"], attempt, "RETRY_FAIL"
                    )
                    if attempt < self.MAX_RETRIES and self._backoff_base > 0:
                        time.sleep(self._backoff_base * attempt)

            # Setelah gagal tepat 3 kali -> pindahkan ke Dead-Letter Queue (DLQ)
            self._broker.moveToDlq(msg, attempts=self.MAX_RETRIES, reason=last_err)
            return {
                "ticket_code": msg["ticket_code"],
                "status": "FAILED_DLQ",
                "attempts": self.MAX_RETRIES,
            }
        finally:
            self._broker.markTaskDone()

    def _workerLoop(self) -> None:
        while not self._stop_event.is_set():
            self.processNext(timeout=0.05)

    def startBackground(self) -> None:
        if self._threads:
            return
        self._stop_event.clear()
        for idx in range(self._concurrency):
            t = threading.Thread(
                target=self._workerLoop,
                name=f"amanah-notif-worker-{idx+1}",
                daemon=True,
            )
            t.start()
            self._threads.append(t)

    def stopBackground(self) -> None:
        self._stop_event.set()
        for t in self._threads:
            t.join(timeout=2.0)
        self._threads.clear()
