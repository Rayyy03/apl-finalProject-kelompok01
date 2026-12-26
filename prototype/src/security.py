"""
Modul 2: Proteksi Identitas Mode Rahasia (Pola Desain 2 - Protection Proxy Pattern)
Memisahkan data diri pelapor ke IdentityVaultDB, memaksa seluruh akses baca melewati
AccessControlGuard (masking [RAHASIA-TERLINDUNGI] & blokir HTTP 403), dan mencatat
setiap aktivitas ke AuditTrailLogger dalam < 200 ms (QA-02 / ADR-002).
"""

import sqlite3
import threading
import time
import uuid
from abc import ABC, abstractmethod
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

from .storage import IReportRepository

MASKED_TOKEN = "[RAHASIA-TERLINDUNGI]"
ANONIM_TOKEN = "[ANONIM]"


class VaultAccessDeniedError(PermissionError):
    """Pengecualian saat aktor tidak berwenang mengakses IdentityVaultDB (HTTP 403)."""


class IdentityVaultDB:
    """Basis data SQLite terpisah khusus menyimpan data diri pelapor non-anonim."""

    def __init__(self, dbPath: Path) -> None:
        self._db_path = Path(dbPath)
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self._db_path), timeout=15.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS identities (
                    identity_ref_id TEXT PRIMARY KEY,
                    reporter_name TEXT NOT NULL,
                    reporter_nim TEXT NOT NULL,
                    reporter_contact TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                """
            )
            conn.commit()

    def saveIdentity(self, data: Dict[str, str]) -> str:
        ref_id = f"VAULT-{uuid.uuid4().hex[:12].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                INSERT INTO identities (
                    identity_ref_id, reporter_name, reporter_nim, reporter_contact, created_at
                ) VALUES (?, ?, ?, ?, ?);
                """,
                (
                    ref_id,
                    data.get("reporter_name", ""),
                    data.get("reporter_nim", ""),
                    data.get("reporter_contact", ""),
                    now_iso,
                ),
            )
            conn.commit()
        return ref_id

    def findIdentity(self, refId: str) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM identities WHERE identity_ref_id = ?;", (refId,)
            ).fetchone()
        return dict(row) if row else None


class AuditTrailLogger:
    """Pencatat jejak audit append-only (hanya INSERT, tanpa UPDATE/DELETE)."""

    def __init__(self, dbPath: Path) -> None:
        self._db_path = Path(dbPath)
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self._db_path), timeout=15.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_logs (
                    audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp_utc TEXT NOT NULL,
                    actor_role TEXT NOT NULL,
                    target_id TEXT NOT NULL,
                    action TEXT NOT NULL,
                    decision TEXT NOT NULL,
                    latency_ms REAL NOT NULL
                );
                """
            )
            conn.commit()

    def logAccess(
        self, role: str, targetId: str, action: str, decision: str, startPerfCounter: float
    ) -> Dict[str, Any]:
        now_iso = datetime.now(timezone.utc).isoformat()
        with self._lock, self._connect() as conn:
            elapsed_ms = round((time.perf_counter() - startPerfCounter) * 1000.0, 3)
            cur = conn.execute(
                """
                INSERT INTO audit_logs (
                    timestamp_utc, actor_role, target_id, action, decision, latency_ms
                ) VALUES (?, ?, ?, ?, ?, ?);
                """,
                (now_iso, role, targetId, action, decision, elapsed_ms),
            )
            conn.commit()
            audit_id = cur.lastrowid
        return {
            "audit_id": audit_id,
            "timestamp_utc": now_iso,
            "actor_role": role,
            "target_id": targetId,
            "action": action,
            "decision": decision,
            "latency_ms": elapsed_ms,
        }

    def listLogs(self) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM audit_logs ORDER BY audit_id ASC;"
            ).fetchall()
        return [dict(r) for r in rows]


class IReportAccessService(ABC):
    """Subject Interface pada Protection Proxy Pattern."""

    @abstractmethod
    def getReport(self, ticketCode: str, role: str) -> Optional[Dict[str, Any]]:
        """Membaca detail laporan sesuai hak akses peran."""

    @abstractmethod
    def getIdentity(self, refId: str, role: str) -> Optional[Dict[str, Any]]:
        """Membaca data identitas pelapor dari IdentityVaultDB."""


class ReportDataService(IReportAccessService):
    """RealSubject yang mengambil data laporan dari ReportCoreDB & IdentityVaultDB."""

    def __init__(
        self, reportRepo: IReportRepository, identityVault: IdentityVaultDB
    ) -> None:
        self._report_repo = reportRepo
        self._vault = identityVault

    def getCoreReportOnly(self, ticketCode: str) -> Optional[Dict[str, Any]]:
        return self._report_repo.findByTicket(ticketCode)

    def getReport(self, ticketCode: str, role: str) -> Optional[Dict[str, Any]]:
        core = self._report_repo.findByTicket(ticketCode)
        if not core:
            return None
        identity = None
        if core.get("identity_ref_id"):
            identity = self._vault.findIdentity(core["identity_ref_id"])
        result = dict(core)
        if identity:
            result["reporter_name"] = identity["reporter_name"]
            result["reporter_nim"] = identity["reporter_nim"]
            result["reporter_contact"] = identity["reporter_contact"]
        else:
            result["reporter_name"] = ANONIM_TOKEN
            result["reporter_nim"] = ANONIM_TOKEN
            result["reporter_contact"] = ANONIM_TOKEN
        return result

    def getIdentity(self, refId: str, role: str) -> Optional[Dict[str, Any]]:
        return self._vault.findIdentity(refId)


class AccessControlGuard(IReportAccessService):
    """
    Protection Proxy di depan ReportDataService & IdentityVaultDB:
    1. Menyamarkan 100% identitas mode Rahasia menjadi [RAHASIA-TERLINDUNGI] bagi Staf Unit
       tanpa menyentuh IdentityVaultDB.
    2. Menolak akses langsung ke IdentityVaultDB selain peran Admin dengan HTTP 403.
    3. Mencatat seluruh keputusan akses ke AuditTrailLogger (< 200 ms).
    """

    def __init__(
        self, realService: ReportDataService, auditLogger: AuditTrailLogger
    ) -> None:
        self._real_service = realService
        self._audit = auditLogger

    def getReport(self, ticketCode: str, role: str) -> Optional[Dict[str, Any]]:
        t0 = time.perf_counter()
        normalized_role = (role or "Public").strip()
        core = self._real_service.getCoreReportOnly(ticketCode)
        if not core:
            self._audit.logAccess(normalized_role, ticketCode, "READ_REPORT", "NOT_FOUND", t0)
            return None

        privacy = core["privacy_mode"]

        # Mode Rahasia dibuka oleh selain Admin (mis. UnitStaff) -> Masking 100% tanpa buka Vault
        if privacy == "Rahasia" and normalized_role != "Admin":
            masked_view = dict(core)
            masked_view.pop("identity_ref_id", None)
            masked_view["reporter_name"] = MASKED_TOKEN
            masked_view["reporter_nim"] = MASKED_TOKEN
            masked_view["reporter_contact"] = MASKED_TOKEN
            self._audit.logAccess(normalized_role, ticketCode, "READ_REPORT_RAHASIA", "MASKED", t0)
            return masked_view

        # Mode Anonim -> Tidak ada data identitas di Vault
        if privacy == "Anonim":
            anon_view = dict(core)
            anon_view.pop("identity_ref_id", None)
            anon_view["reporter_name"] = ANONIM_TOKEN
            anon_view["reporter_nim"] = ANONIM_TOKEN
            anon_view["reporter_contact"] = ANONIM_TOKEN
            self._audit.logAccess(normalized_role, ticketCode, "READ_REPORT_ANONIM", "ALLOW_ANONIM", t0)
            return anon_view

        # Admin atau Mode Terbuka -> Delegasikan ke RealSubject
        full_view = self._real_service.getReport(ticketCode, normalized_role)
        self._audit.logAccess(normalized_role, ticketCode, f"READ_REPORT_{privacy.upper()}", "ALLOW", t0)
        return full_view

    def getIdentity(self, refId: str, role: str) -> Optional[Dict[str, Any]]:
        t0 = time.perf_counter()
        normalized_role = (role or "Public").strip()
        if normalized_role != "Admin":
            self._audit.logAccess(normalized_role, refId, "DIRECT_VAULT_ACCESS", "DENY_403", t0)
            raise VaultAccessDeniedError(
                f"HTTP 403 Forbidden: Peran '{normalized_role}' dilarang mengakses IdentityVaultDB secara langsung."
            )

        identity = self._real_service.getIdentity(refId, normalized_role)
        self._audit.logAccess(normalized_role, refId, "DIRECT_VAULT_ACCESS", "ALLOW_VAULT", t0)
        return identity
