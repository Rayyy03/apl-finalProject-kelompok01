"""
Entrypoint Aplikasi Prototipe AMANAH UMI (ReportService & ReportController - FastAPI)
Menyediakan 4 endpoint inti:
1. POST /api/reports                   -> Kirim laporan + bukti <= 10 MB + disposisi + antrean notifikasi
2. GET  /api/amanah/cek/{ticket_code}  -> Cek status tiket publik tanpa login SSO (< 2 detik)
3. GET  /api/reports/{ticket_code}     -> Buka detail laporan via AccessControlGuard (masking Rahasia)
4. GET  /api/vault/{identity_ref_id}   -> Uji akses langsung IdentityVaultDB (tolak HTTP 403 selain Admin)
"""

import base64
import uuid
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, Dict, Literal, Optional

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from .disposition import DispositionRuleEngine
from .notification import (
    ExternalNotificationGateway,
    NotificationQueueBroker,
    NotificationWorker,
)
from .security import (
    AccessControlGuard,
    AuditTrailLogger,
    IdentityVaultDB,
    ReportDataService,
    VaultAccessDeniedError,
)
from .storage import (
    EvidenceObjectStore,
    EvidenceSizeLimitError,
    EvidenceValidationError,
    IEvidenceRepository,
    IReportRepository,
    ReportCoreDB,
)


class ReportCreateRequest(BaseModel):
    report_type: str = Field(..., examples=["Pengaduan"])
    category: str = Field(..., examples=["Kekerasan Seksual"])
    urgency: Literal["Rendah", "Sedang", "Tinggi"] = "Tinggi"
    privacy_mode: Literal["Terbuka", "Rahasia", "Anonim"] = "Rahasia"
    chronology: str = Field(..., min_length=5)
    reporter_name: Optional[str] = None
    reporter_nim: Optional[str] = None
    reporter_contact: Optional[str] = None
    evidence_filename: Optional[str] = None
    evidence_content_b64: Optional[str] = None
    simulate_gateway_fail: bool = False


class ReportService:
    """Pengatur alur aplikasi (Application Service) yang menghubungkan ke-3 modul inti."""

    def __init__(
        self,
        ruleEngine: DispositionRuleEngine,
        reportRepo: IReportRepository,
        evidenceRepo: IEvidenceRepository,
        identityVault: IdentityVaultDB,
        queueBroker: NotificationQueueBroker,
    ) -> None:
        self.rule_engine = ruleEngine
        self.report_repo = reportRepo
        self.evidence_repo = evidenceRepo
        self.identity_vault = identityVault
        self.queue_broker = queueBroker

    def submitReport(self, dto: ReportCreateRequest) -> Dict[str, Any]:
        if dto.privacy_mode in ("Terbuka", "Rahasia"):
            if not (dto.reporter_name and dto.reporter_nim and dto.reporter_contact):
                raise ValueError(
                    f"Mode '{dto.privacy_mode}' mewajibkan pengisian nama, NIM/NIP, dan kontak pelapor."
                )

        # 1. Validasi & simpan berkas bukti <= 10 MB ke EvidenceObjectStore (Repository Pattern)
        evidence_meta: Optional[Dict[str, Any]] = None
        if dto.evidence_filename and dto.evidence_content_b64 is not None:
            raw_bytes = base64.b64decode(dto.evidence_content_b64)
            evidence_meta = self.evidence_repo.saveFile(dto.evidence_filename, raw_bytes)

        # 2. Tentukan unit tujuan menggunakan DispositionRuleEngine (Strategy Pattern)
        target_unit = self.rule_engine.resolveUnit(dto.report_type, dto.category)

        # 3. Simpan identitas ke IdentityVaultDB khusus non-anonim (Mode Anonim = tanpa simpan PII)
        identity_ref_id: Optional[str] = None
        if dto.privacy_mode != "Anonim":
            identity_ref_id = self.identity_vault.saveIdentity(
                {
                    "reporter_name": dto.reporter_name or "",
                    "reporter_nim": dto.reporter_nim or "",
                    "reporter_contact": dto.reporter_contact or "",
                }
            )

        # 4. Simpan data tiket inti ke ReportCoreDB (dengan rollback file jika simpan DB gagal)
        ticket_code = f"AMANAH-{uuid.uuid4().hex[:6].upper()}"
        try:
            saved = self.report_repo.saveReport(
                {
                    "ticket_code": ticket_code,
                    "report_type": dto.report_type,
                    "category": dto.category,
                    "urgency": dto.urgency,
                    "privacy_mode": dto.privacy_mode,
                    "chronology": dto.chronology,
                    "target_unit": target_unit,
                    "status": "DIDISPOSISIKAN",
                    "identity_ref_id": identity_ref_id,
                    "evidence_key": evidence_meta["object_key"] if evidence_meta else None,
                    "evidence_name": evidence_meta["original_name"] if evidence_meta else None,
                    "evidence_size": evidence_meta["size_bytes"] if evidence_meta else 0,
                    "evidence_sha256": evidence_meta["sha256"] if evidence_meta else None,
                }
            )
        except Exception:
            if evidence_meta:
                self.evidence_repo.deleteFile(evidence_meta["object_key"])
            raise

        # 5. Masukkan tugas notifikasi ke NotificationQueueBroker secara asinkron (tanpa menunggu gateway)
        notif_target = (
            dto.reporter_contact
            if (dto.privacy_mode != "Anonim" and dto.reporter_contact)
            else f"unit:{target_unit}"
        )
        message_id = self.queue_broker.enqueue(
            {
                "ticket_code": ticket_code,
                "channel": "Email/WhatsApp",
                "target": notif_target,
                "message": f"Tiket {ticket_code} tercatat dan diteruskan ke {target_unit}.",
                "simulate_fail": dto.simulate_gateway_fail,
            }
        )

        return {
            "ticket_code": saved["ticket_code"],
            "status": saved["status"],
            "privacy_mode": saved["privacy_mode"],
            "target_unit": saved["target_unit"],
            "identity_ref_id": identity_ref_id,
            "evidence_key": saved["evidence_key"],
            "notification_message_id": message_id,
            "created_at": saved["created_at"],
        }

    def trackTicketPublic(self, ticketCode: str) -> Optional[Dict[str, Any]]:
        """Jalur baca cepat /amanah/cek menggunakan indeks unik ticket_code tanpa buka Vault/BLOB."""
        core = self.report_repo.findByTicket(ticketCode)
        if not core:
            return None
        return {
            "ticket_code": core["ticket_code"],
            "category": core["category"],
            "urgency": core["urgency"],
            "target_unit": core["target_unit"],
            "status": core["status"],
            "created_at": core["created_at"],
        }


def create_app(
    dataDir: Optional[Path] = None,
    gatewayMode: str = "normal",
    gatewayDelaySec: float = 0.0,
) -> FastAPI:
    """Factory pembuatan aplikasi FastAPI Modular Monolith AMANAH UMI."""
    base_dir = Path(dataDir) if dataDir else (Path(__file__).resolve().parent.parent / "runtime_data")
    base_dir.mkdir(parents=True, exist_ok=True)

    rule_engine = DispositionRuleEngine()
    report_db = ReportCoreDB(base_dir / "report_core.db")
    evidence_store = EvidenceObjectStore(base_dir / "evidence_objects")
    identity_vault = IdentityVaultDB(base_dir / "identity_vault.db")
    audit_logger = AuditTrailLogger(base_dir / "audit_trail.db")

    real_access_service = ReportDataService(report_db, identity_vault)
    access_guard = AccessControlGuard(real_access_service, audit_logger)

    gateway = ExternalNotificationGateway(mode=gatewayMode, delaySec=gatewayDelaySec)
    queue_broker = NotificationQueueBroker()
    notif_worker = NotificationWorker(queue_broker, gateway, backoffBaseSec=0.01, concurrency=4)

    report_service = ReportService(
        ruleEngine=rule_engine,
        reportRepo=report_db,
        evidenceRepo=evidence_store,
        identityVault=identity_vault,
        queueBroker=queue_broker,
    )

    @asynccontextmanager
    async def lifespan(application: FastAPI):
        notif_worker.startBackground()
        try:
            yield
        finally:
            notif_worker.stopBackground()

    application = FastAPI(
        title="Prototipe Subsistem AMANAH UMI (ADD 3.0)",
        version="1.0.0",
        lifespan=lifespan,
    )

    # Simpan referensi komponen di app.state untuk inspeksi pengujian otomatis T28
    application.state.rule_engine = rule_engine
    application.state.report_db = report_db
    application.state.evidence_store = evidence_store
    application.state.identity_vault = identity_vault
    application.state.audit_logger = audit_logger
    application.state.access_guard = access_guard
    application.state.gateway = gateway
    application.state.queue_broker = queue_broker
    application.state.notif_worker = notif_worker
    application.state.report_service = report_service

    # --- ENDPOINT 1: Kirim Laporan & Unggah Bukti <= 10 MB (UC-01, UC-02, QA-01, QA-03) ---
    @application.post("/api/reports", status_code=201)
    def post_report(payload: ReportCreateRequest) -> Dict[str, Any]:
        try:
            return report_service.submitReport(payload)
        except EvidenceSizeLimitError as exc:
            raise HTTPException(status_code=413, detail=str(exc)) from exc
        except (EvidenceValidationError, ValueError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    # --- ENDPOINT 2: Pelacakan Status Tiket Publik Tanpa SSO (UC-04, QA-03) ---
    @application.get("/api/amanah/cek/{ticket_code}")
    def track_ticket(ticket_code: str) -> Dict[str, Any]:
        view = report_service.trackTicketPublic(ticket_code)
        if not view:
            raise HTTPException(status_code=404, detail="Kode tiket tidak ditemukan.")
        return view

    # --- ENDPOINT 3: Buka Detail Laporan via AccessControlGuard / Protection Proxy (UC-03, QA-02) ---
    @application.get("/api/reports/{ticket_code}")
    def get_report_detail(
        ticket_code: str,
        x_actor_role: str = Header(default="UnitStaff"),
    ) -> Dict[str, Any]:
        report = access_guard.getReport(ticket_code, role=x_actor_role)
        if not report:
            raise HTTPException(status_code=404, detail="Laporan tidak ditemukan.")
        return report

    # --- ENDPOINT 4: Akses Langsung IdentityVaultDB via AccessControlGuard (QA-02 HTTP 403) ---
    @application.get("/api/vault/{identity_ref_id}")
    def get_vault_identity(
        identity_ref_id: str,
        x_actor_role: str = Header(default="UnitStaff"),
    ) -> Dict[str, Any]:
        try:
            identity = access_guard.getIdentity(identity_ref_id, role=x_actor_role)
        except VaultAccessDeniedError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        if not identity:
            raise HTTPException(status_code=404, detail="Data identitas tidak ditemukan.")
        return identity

    return application


app = create_app()
