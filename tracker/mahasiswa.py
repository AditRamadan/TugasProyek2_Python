"""
Modul Mahasiswa
Berisi kelas Mahasiswa untuk menyimpan data dasar mahasiswa.
"""

class Mahasiswa:
    def __init__(self, nim, nama, hadir_persen=0):
        """Inisialisasi data mahasiswa"""
        self.nim = nim
        self.nama = nama
        self._hadir_persen = 0 
        self.hadir_persen = hadir_persen

    @property
    def hadir_persen(self):
        """Mengambil nilai kehadiran (0–100)"""
        return self._hadir_persen

    @hadir_persen.setter
    def hadir_persen(self, value):
        """Validasi nilai kehadiran"""
        if not (0 <= value <= 100):
            raise ValueError("Persentase kehadiran harus antara 0–100")
        self._hadir_persen = value

    def info(self):
        """Mengembalikan informasi singkat mahasiswa"""
        return f"{self.nim} - {self.nama} ({self.hadir_persen}%)"

    def __repr__(self):
        return f"<Mahasiswa {self.nim} - {self.nama}>"
