"""
Aplikasi Utama Student Performance Tracker
Menjalankan menu interaktif untuk mengelola data mahasiswa, nilai, dan laporan.
"""

from tracker.rekap_kelas import RekapKelas
from tracker.report import build_markdown_report, save_text


def main():
    rekap = RekapKelas()

    while True:
        print("\n=== Student Performance Tracker ===")
        print("1) Tambah Mahasiswa")
        print("2) Ubah Presensi")
        print("3) Ubah Nilai")
        print("4) Lihat Rekap")
        print("5) Simpan Laporan Markdown")
        print("6) Keluar")

        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            nim = input("Masukkan NIM: ").strip()
            nama = input("Masukkan Nama: ").strip()
            try:
                hadir = float(input("Masukkan persentase kehadiran (0-100): "))
            except ValueError:
                print("❌ Input tidak valid.")
                continue
            rekap.tambah_mahasiswa(nim, nama, hadir)

        elif pilihan == "2":
            nim = input("Masukkan NIM mahasiswa: ").strip()
            try:
                hadir = float(input("Masukkan persentase kehadiran baru: "))
            except ValueError:
                print("❌ Input tidak valid.")
                continue
            rekap.set_hadir(nim, hadir)

        elif pilihan == "3":
            nim = input("Masukkan NIM mahasiswa: ").strip()
            try:
                quiz = float(input("Nilai Quiz (0-100): "))
                tugas = float(input("Nilai Tugas (0-100): "))
                uts = float(input("Nilai UTS (0-100): "))
                uas = float(input("Nilai UAS (0-100): "))
            except ValueError:
                print("❌ Input nilai harus berupa angka.")
                continue
            rekap.set_penilaian(nim, quiz, tugas, uts, uas)

        elif pilihan == "4":
            rekap.tampilkan_rekap()

        elif pilihan == "5":
            records = rekap.rekap()
            if not records:
                print("Belum ada data untuk disimpan.")
                continue
            md_text = build_markdown_report(records)
            save_text("out/report.md", md_text)

        elif pilihan == "6":
            print("Terima kasih telah menggunakan Student Performance Tracker!")
            break

        else:
            print("❌ Pilihan tidak valid. Coba lagi.")


if __name__ == "__main__":
    main()
