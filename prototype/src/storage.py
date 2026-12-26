"""
Modul Penyimpanan (Pola Desain 3 - Murni Repository Pattern)
Memisahkan penyimpanan data inti tiket (ReportCoreDB) dan penyimpanan berkas bukti
maksimal 10 MB (EvidenceObjectStore) di balik kontrak antarmuka Repository (ADR-001).
"""

import hashlib
import sqlite3
import threading
import uuid
from abc import ABC, abstractmethod
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class EvidenceValidationError(ValueError):
    """Kesalahan validasi format berkas bukti (HTTP 400)."""


class EvidenceSizeLimitError(ValueError):
    """Kesalahan ukuran berkas bukti melebihi batas 10 MB (HTTP 413)."""


class IReportRepository(ABC):
    """Antarmuka Repository Pattern untuk penyimpanan data inti tiket laporan."""

    @abstractmethod
    def saveReport(self, report: Dict[str, Any]) -> Dict[str, Any]:
        """Menyimpan data inti laporan tanpa kolom PII maupun BLOB."""

    @abstractmethod
    def findByTicket(self, ticketCode: str) -> Optional[Dict[str, Any]]:
        """Mencari laporan berdasarkan ticket_code terindeks unik."""

    @abstractmethod
    def updateStatus(self, ticketCode: str, newStatus: str) -> bool:
        """Memperbarui status tindak lanjut tiket."""


class ReportCoreDB(IReportRepository):
    """Implementasi SQLite lokal untuk data inti laporan (tanpa PII & tanpa BLOB)."""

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
        conn.execute("PRAGMA busy_timeout=10000;")
        return conn

    def _init_schema(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS reports (
                    ticket_code TEXT PRIMARY KEY,
                    report_type TEXT NOT NULL,
                    category TEXT NOT NULL,
                    urgency TEXT NOT NULL,
                    privacy_mode TEXT NOT NULL,
                    chronology TEXT NOT NULL,
                    target_unit TEXT NOT NULL,
                    status TEXT NOT NULL,
                    identity_ref_id TEXT,
                    evidence_key TEXT,
                    evidence_name TEXT,
                    evidence_size INTEGER DEFAULT 0,
                    evidence_sha256 TEXT,
                    created_at TEXT NOT NULL
                );
                """
            )
            conn.execute(
                "CREATE UNIQUE INDEX IF NOT EXISTS idx_reports_ticket_code ON reports(ticket_code);"
            )
            conn.commit()

    def saveReport(self, report: Dict[str, Any]) -> Dict[str, Any]:
        now_iso = datetime.now(timezone.utc).isoformat()
        record = {
            "ticket_code": report["ticket_code"],
            "report_type": report["report_type"],
            "category": report["category"],
            "urgency": report.get("urgency", "Sedang"),
            "privacy_mode": report["privacy_mode"],
            "chronology": report["chronology"],
            "target_unit": report["target_unit"],
            "status": report.get("status", "TERCATAT"),
            "identity_ref_id": report.get("identity_ref_id"),
            "evidence_key": report.get("evidence_key"),
            "evidence_name": report.get("evidence_name"),
            "evidence_size": report.get("evidence_size", 0),
            "evidence_sha256": report.get("evidence_sha256"),
            "created_at": report.get("created_at", now_iso),
        }
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                INSERT INTO reports (
                    ticket_code, report_type, category, urgency, privacy_mode,
                    chronology, target_unit, status, identity_ref_id,
                    evidence_key, evidence_name, evidence_size, evidence_sha256, created_at
                ) VALUES (
                    :ticket_code, :report_type, :category, :urgency, :privacy_mode,
                    :chronology, :target_unit, :status, :identity_ref_id,
                    :evidence_key, :evidence_name, :evidence_size, :evidence_sha256, :created_at
                );
                """,
                record,
            )
            conn.commit()
        return record

    def findByTicket(self, ticketCode: str) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM reports WHERE ticket_code = ?;", (ticketCode,)
            ).fetchone()
        return dict(row) if row else None

    def updateStatus(self, ticketCode: str, newStatus: str) -> bool:
        with self._lock, self._connect() as conn:
            cur = conn.execute(
                "UPDATE reports SET status = ? WHERE ticket_code = ?;",
                (newStatus, ticketCode),
            )
            conn.commit()
            return cur.rowcount > 0

    def inspectColumns(self) -> List[Dict[str, str]]:
        """Helper verifikasi T28 untuk memastikan 0 kolom BLOB dan 0 kolom PII di DB utama."""
        with self._connect() as conn:
            rows = conn.execute("PRAGMA table_info(reports);").fetchall()
        return [{"name": r["name"], "type": r["type"]} for r in rows]


class IEvidenceRepository(ABC):
    """Antarmuka Repository Pattern untuk penyimpanan berkas bukti pendukung."""

    @abstractmethod
    def saveFile(self, filename: str, content: bytes) -> Dict[str, Any]:
        """Memvalidasi tipe & ukuran <= 10 MB lalu menyimpan berkas di luar DB utama."""

    @abstractmethod
    def deleteFile(self, objectKey: str) -> bool:
        """Menghapus berkas bukti (kompensasi rollback jika simpan DB gagal)."""


class EvidenceObjectStore(IEvidenceRepository):
    """Penyimpanan berkas terpisah (Object Storage lokal) dengan batas ketat 10 MB."""

    MAX_SIZE_BYTES: int = 10 * 1024 * 1024  # 10 MB (CON-02)
    ALLOWED_EXTENSIONS = {".pdf", ".jpg", ".png", ".docx", ".mp4", ".mp3"}

    def __init__(self, storageDir: Path) -> None:
        self._storage_dir = Path(storageDir)
        self._storage_dir.mkdir(parents=True, exist_ok=True)

    def saveFile(self, filename: str, content: bytes) -> Dict[str, Any]:
        ext = Path(filename).suffix.lower()
        if ext not in self.ALLOWED_EXTENSIONS:
            raise EvidenceValidationError(
                f"Format berkas '{ext}' ditolak. Format diizinkan: PDF, JPG, PNG, DOCX, MP4, MP3."
            )
        size_bytes = len(content)
        if size_bytes == 0:
            raise EvidenceValidationError("Berkas bukti tidak boleh kosong (0 byte).")
        if size_bytes > self.MAX_SIZE_BYTES:
            raise EvidenceSizeLimitError(
                f"Ukuran berkas ({size_bytes} byte) melebihi batas maksimal 10 MB ({self.MAX_SIZE_BYTES} byte)."
            )

        checksum = hashlib.sha256(content).hexdigest()
        object_key = f"EVD-{uuid.uuid4().hex[:12]}{ext}"
        target_path = self._storage_dir / object_key
        target_path.write_bytes(content)

        return {
            "object_key": object_key,
            "original_name": Path(filename).name,
            "size_bytes": size_bytes,
            "sha256": checksum,
        }

    def deleteFile(self, objectKey: str) -> bool:
        target_path = self._storage_dir / objectKey
        if target_path.exists():
            target_path.unlink()
            return True
        return False
