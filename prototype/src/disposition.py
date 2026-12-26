"""
Modul 1: DispositionRuleEngine (Pola Desain 1 - Strategy Pattern)
Mengisolasi aturan pemetaan 5 jenis laporan & 15 kategori AMANAH UMI ke unit tujuan
agar perubahan aturan rute selesai <= 2 jam tanpa mengubah ReportController (QA-01).
"""

from abc import ABC, abstractmethod
from typing import List

ALL_REPORT_TYPES: List[str] = [
    "Aspirasi",
    "Pengaduan",
    "Saran",
    "Apresiasi",
    "Permohonan Informasi",
]

ALL_CATEGORIES: List[str] = [
    "Akademik",
    "Kemahasiswaan",
    "SDM",
    "Keuangan",
    "Sarana Prasarana",
    "Pelayanan",
    "Penelitian",
    "Pengabdian",
    "Dakwah",
    "Etika",
    "Gratifikasi",
    "Korupsi",
    "Kekerasan Seksual",
    "Perundungan",
    "Diskriminasi",
    "Lainnya",
]


class IDispositionStrategy(ABC):
    """Antarmuka Strategy Pattern untuk penentuan unit tujuan disposisi."""

    @abstractmethod
    def supports(self, category: str) -> bool:
        """Mengembalikan True jika strategi ini menangani kategori tersebut."""

    @abstractmethod
    def getTargetUnit(self, reportType: str, category: str) -> str:
        """Mengembalikan nama unit kerja tujuan disposisi."""


class SensitiveRoutingStrategy(IDispositionStrategy):
    """Strategi rute khusus kategori sensitif/etik ke Satgas PPKS & Komite Etik."""

    SENSITIVE_CATEGORIES = {
        "Etika",
        "Gratifikasi",
        "Korupsi",
        "Kekerasan Seksual",
        "Perundungan",
        "Diskriminasi",
    }

    def supports(self, category: str) -> bool:
        return category in self.SENSITIVE_CATEGORIES

    def getTargetUnit(self, reportType: str, category: str) -> str:
        return "Satgas PPKS & Komite Etik"


class AcademicRoutingStrategy(IDispositionStrategy):
    """Strategi rute kategori akademik, kemahasiswaan, tridharma, dan dakwah."""

    ACADEMIC_CATEGORIES = {
        "Akademik",
        "Kemahasiswaan",
        "Penelitian",
        "Pengabdian",
        "Dakwah",
    }

    def supports(self, category: str) -> bool:
        return category in self.ACADEMIC_CATEGORIES

    def getTargetUnit(self, reportType: str, category: str) -> str:
        return "Biro Akademik & Fakultas"


class GeneralRoutingStrategy(IDispositionStrategy):
    """Strategi rute layanan umum, operasional kampus, dan fallback kategori Lainnya."""

    GENERAL_CATEGORIES = {
        "Sarana Prasarana",
        "Keuangan",
        "SDM",
        "Pelayanan",
        "Lainnya",
    }

    def supports(self, category: str) -> bool:
        return category in self.GENERAL_CATEGORIES or True

    def getTargetUnit(self, reportType: str, category: str) -> str:
        if reportType == "Permohonan Informasi":
            return "PPID & Humas UMI"
        return "Biro Umum & Admin AMANAH"


class DispositionRuleEngine:
    """Context pada Strategy Pattern yang memilih strategi rute kategori yang sesuai."""

    def __init__(self) -> None:
        self._strategies: List[IDispositionStrategy] = [
            SensitiveRoutingStrategy(),
            AcademicRoutingStrategy(),
            GeneralRoutingStrategy(),
        ]

    def registerStrategy(
        self, strategy: IDispositionStrategy, priorityFirst: bool = True
    ) -> None:
        """Menambah/mengganti strategi rute tanpa mengubah kode formulir publik."""
        if priorityFirst:
            self._strategies.insert(0, strategy)
        else:
            self._strategies.append(strategy)

    def resolveUnit(self, reportType: str, category: str) -> str:
        """Menentukan unit tujuan berdasarkan daftar strategi aktif."""
        for strategy in self._strategies:
            if strategy.supports(category):
                return strategy.getTargetUnit(reportType, category)
        return "Biro Umum & Admin AMANAH"
