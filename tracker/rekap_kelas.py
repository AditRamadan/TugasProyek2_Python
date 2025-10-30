"""
Modul RekapKelas
Mengelola koleksi mahasiswa dan penilaiannya.
"""

from tracker.mahasiswa import Mahasiswa
from tracker.penilaian import Penilaian


class RekapKelas:
    """Manajer untuk data mahasiswa dan penilaiannya"""

    def __init__(self):
        # struktur data utama: {nim: {'mhs': obj, 'nilai': obj}}
        self.data = {}

    def tambah_mahasiswa(self, nim, nama, hadir_persen=0):
        """Tambah mahasiswa baru"""
        if nim in self.data:
            print(f"Mahasiswa dengan NIM {nim} sudah terdaftar.")
            return
        self.data[nim] = {
            "mhs": Mahasiswa(nim, nama, hadir_persen),
            "nilai": Penilaian()
        }
        print(f"✅ Mahasiswa {nama} berhasil ditambahkan.")

    def set_hadir(self, nim, persen):
        """Ubah persentase kehadiran mahasiswa"""
        if nim not in self.data:
            print(f"NIM {nim} tidak ditemukan.")
            return
        try:
            self.data[nim]["mhs"].hadir_persen = persen
            print(f"✅ Presensi {nim} diubah ke {persen}%.")
        except ValueError as e:
            print("❌", e)

    def set_penilaian(self, nim, quiz, tugas, uts, uas):
        """Ubah nilai mahasiswa"""
        if nim not in self.data:
            print(f"NIM {nim} tidak ditemukan.")
            return
        try:
            self.data[nim]["nilai"] = Penilaian(quiz, tugas, uts, uas)
            print(f"✅ Nilai mahasiswa {nim} diperbarui.")
        except ValueError as e:
            print("❌", e)

    def predikat(self, nilai):
        """Konversi nilai numerik menjadi huruf A–E"""
        if nilai >= 85:
            return "A"
        elif nilai >= 75:
            return "B"
        elif nilai >= 65:
            return "C"
        elif nilai >= 50:
            return "D"
        else:
            return "E"

    def rekap(self):
        """Kembalikan list dict berisi data rekap mahasiswa"""
        hasil = []
        for nim, obj in self.data.items():
            mhs = obj["mhs"]
            nilai = obj["nilai"].nilai_akhir()
            hasil.append({
                "nim": nim,
                "nama": mhs.nama,
                "hadir": mhs.hadir_persen,
                "nilai_akhir": nilai,
                "predikat": self.predikat(nilai)
            })
        return hasil

    def tampilkan_rekap(self):
        """Cetak tabel sederhana ke terminal"""
        if not self.data:
            print("Belum ada data mahasiswa.")
            return
        print("\n=== REKAP NILAI MAHASISWA ===")
        print(f"{'NIM':<10} {'Nama':<15} {'Hadir%':>8} {'Nilai':>8} {'Predikat':>9}")
        print("-" * 55)
        for r in self.rekap():
            print(f"{r['nim']:<10} {r['nama']:<15} {r['hadir']:>8.1f} {r['nilai_akhir']:>8.2f} {r['predikat']:>9}")
        print("-" * 55)
