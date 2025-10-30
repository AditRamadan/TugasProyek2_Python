"""
Modul Penilaian
Berisi kelas Penilaian untuk menyimpan dan menghitung nilai akhir mahasiswa.
"""

class Penilaian:
    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        """Inisialisasi nilai"""
        self.quiz = quiz
        self.tugas = tugas
        self.uts = uts
        self.uas = uas

    @staticmethod
    def _validasi_nilai(value):
        if not (0 <= value <= 100):
            raise ValueError("Nilai harus antara 0–100")

    # properti untuk validasi otomatis
    @property
    def quiz(self):
        return self._quiz

    @quiz.setter
    def quiz(self, value):
        self._validasi_nilai(value)
        self._quiz = value

    @property
    def tugas(self):
        return self._tugas

    @tugas.setter
    def tugas(self, value):
        self._validasi_nilai(value)
        self._tugas = value

    @property
    def uts(self):
        return self._uts

    @uts.setter
    def uts(self, value):
        self._validasi_nilai(value)
        self._uts = value

    @property
    def uas(self):
        return self._uas

    @uas.setter
    def uas(self, value):
        self._validasi_nilai(value)
        self._uas = value

    def nilai_akhir(self):
        """Hitung nilai akhir dengan bobot 15%, 25%, 25%, 35%"""
        return round(
            (self.quiz * 0.15)
            + (self.tugas * 0.25)
            + (self.uts * 0.25)
            + (self.uas * 0.35),
            2
        )

    def __repr__(self):
        return f"<Penilaian: {self.nilai_akhir()}>"
