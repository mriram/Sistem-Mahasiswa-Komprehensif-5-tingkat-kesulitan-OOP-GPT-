# --- Level 1 ---

def format_nama(nama: str) -> str:
    return nama.title()

class Mahasiswa:
    def __init__(self, nim: str, nama: str, jurusan: str):
        self.nim = nim
        self.nama = format_nama(nama)
        self.jurusan = jurusan

    def tampilkan_info(self):
        print(f"NIM    : {self.nim}")
        print(f"Nama   : {self.nama}")
        print(f"Jurusan: {self.jurusan}")
        print("-" * 30)

# Demo:
m1 = Mahasiswa("23111001", "ani yuli", "Informatika")
m2 = Mahasiswa("23111002", "budi pratama", "Sistem Informasi")
m3 = Mahasiswa("23111003", "citra rahayu", "Teknik Komputer")

for m in (m1, m2, m3):
    m.tampilkan_info()

# --- Level 2 ---

class MataKuliah:
    def __init__(self, kode: str, nama: str, sks: int):
        self.kode = kode
        self.nama = nama
        self.sks = sks

class KRS:
    def __init__(self, mahasiswa):
        self.mahasiswa = mahasiswa
        self.daftar_mk: list[MataKuliah] = []

    def tambah_mk(self, mk: MataKuliah):
        self.daftar_mk.append(mk)

    def total_sks(self) -> int:
        return sum(mk.sks for mk in self.daftar_mk)

def cetak_krs(krs: KRS):
    print(f"KRS Mahasiswa: {krs.mahasiswa.nama} ({krs.mahasiswa.nim})")
    print("Daftar Mata Kuliah:")
    for mk in krs.daftar_mk:
        print(f"- {mk.kode} {mk.nama} ({mk.sks} SKS)")
    print(f"Total SKS: {krs.total_sks()}")
    print("-" * 40)

# Reuse Mahasiswa dari Level 1 (atau definisikan ulang cepat):
m = Mahasiswa("23111001", "ani yuli", "Informatika")

mk1 = MataKuliah("IF101", "Algoritma & Pemrograman", 3)
mk2 = MataKuliah("IF102", "Struktur Data", 3)
mk3 = MataKuliah("UN101", "Pendidikan Pancasila", 2)

krs = KRS(m)
krs.tambah_mk(mk1)
krs.tambah_mk(mk2)
krs.tambah_mk(mk3)

cetak_krs(krs)

# --- Level 3 ---

class Akun:
    def __init__(self, username: str, email: str):
        self.username = username
        self.email = email

    def info(self):
        print(f"Username: {self.username}")
        print(f"Email   : {self.email}")

class AkunMahasiswa(Akun):
    def __init__(self, username: str, email: str, profil_mahasiswa: Mahasiswa):
        super().__init__(username, email)
        self.profil = profil_mahasiswa

    # override
    def info(self):
        super().info()
        print(f"NIM     : {self.profil.nim}")
        print(f"Jurusan : {self.profil.jurusan}")
        print("-" * 30)

class AkunDosen(Akun):
    def __init__(self, username: str, email: str, nidn: str):
        super().__init__(username, email)
        self.nidn = nidn

    # override
    def info(self):
        super().info()
        print(f"NIDN    : {self.nidn}")
        print("-" * 30)

# Demo:
m = Mahasiswa("23111001", "ani yuli", "Informatika")
akun_mhs = AkunMahasiswa("ani01", "ani@kampus.ac.id", m)
akun_dsn = AkunDosen("dosen.if", "dosen@if.kampus.ac.id", "0123456789")

akun_mhs.info()
akun_dsn.info()

# --- Level 4 ---

class Mahasiswa:
    def __init__(self, nim: str, nama: str, jurusan: str, ipk: float = 0.0):
        self.nim = nim
        self.nama = format_nama(nama)
        self.jurusan = jurusan
        self.__ipk = 0.0
        self.ipk = ipk  # gunakan setter untuk validasi awal

    @property
    def ipk(self) -> float:
        return self.__ipk

    @ipk.setter
    def ipk(self, value: float):
        if not (0.0 <= value <= 4.0):
            raise ValueError("IPK harus antara 0.0 sampai 4.0")
        self.__ipk = float(value)

    def tampilkan_info(self):
        print(f"NIM    : {self.nim}")
        print(f"Nama   : {self.nama}")
        print(f"Jurusan: {self.jurusan}")
        print(f"IPK    : {self.ipk:.2f}")
        print("-" * 30)

class Tagihan:
    def __init__(self):
        self.__saldo = 0  # rupiah

    def tambah_tagihan(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah tagihan harus > 0")
        self.__saldo += jumlah

    def bayar(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah bayar harus > 0")
        if jumlah > self.__saldo:
            raise ValueError("Saldo tidak mencukupi untuk membayar")
        self.__saldo -= jumlah

    def lihat_saldo(self) -> int:
        return self.__saldo

# Demo:
m = Mahasiswa("23111001", "ani yuli", "Informatika", ipk=3.4)
m.tampilkan_info()

# Uji setter IPK valid & tidak valid
try:
    m.ipk = 4.1  # harusnya error
except ValueError as e:
    print("Gagal set IPK:", e)

# Hubungkan Tagihan ke Mahasiswa (via atribut dinamis sederhana)
m.tagihan = Tagihan()
m.tagihan.tambah_tagihan(5_000_000)  # tambah 5 juta
m.tagihan.bayar(1_500_000)           # bayar 1.5 juta
print("Sisa saldo tagihan:", m.tagihan.lihat_saldo())

# --- Level 5 ---

class MataKuliah:
    def __init__(self, kode: str, nama: str, sks: int):
        self.kode = kode
        self.nama = nama
        self.sks = sks

class MataKuliahTeori(MataKuliah):
    def hitung_nilai(self, uts: float, uas: float, tugas: float) -> float:
        return 0.30 * uts + 0.40 * uas + 0.30 * tugas

    # antarmuka polimorfik
    def nilai_akhir(self, **komp) -> float:
        return self.hitung_nilai(uts=komp["uts"], uas=komp["uas"], tugas=komp["tugas"])

class MataKuliahPraktikum(MataKuliah):
    def hitung_nilai(self, praktikum: float, proyek: float, kehadiran: float) -> float:
        return 0.40 * praktikum + 0.50 * proyek + 0.10 * kehadiran

    # antarmuka polimorfik
    def nilai_akhir(self, **komp) -> float:
        return self.hitung_nilai(
            praktikum=komp["praktikum"],
            proyek=komp["proyek"],
            kehadiran=komp["kehadiran"],
        )

class KRS:
    def __init__(self, mahasiswa):
        self.mahasiswa = mahasiswa
        self.daftar_mk: list[MataKuliah] = []

    def tambah_mk(self, mk: MataKuliah):
        self.daftar_mk.append(mk)

    def total_sks(self) -> int:
        return sum(mk.sks for mk in self.daftar_mk)

def rekap_nilai(krs: KRS, mapping_komponen: dict[str, dict]) -> dict[str, float]:
    """
    mapping_komponen: {"IF101": {"uts":..,"uas":..,"tugas":..}, "IF103": {"proyek":.., ...}, ...}
    """
    hasil = {}
    for mk in krs.daftar_mk:
        if hasattr(mk, "nilai_akhir"):
            # panggil dengan **kwargs polimorfik
            nilai = mk.nilai_akhir(**mapping_komponen.get(mk.kode, {}))
            hasil[mk.kode] = nilai
    return hasil

def konversi_mutu(nilai_angka: float) -> int:
    # skala sederhana (silakan sesuaikan ambang batas)
    if nilai_angka >= 85: return 4  # A
    if nilai_angka >= 75: return 3  # B
    if nilai_angka >= 65: return 2  # C
    if nilai_angka >= 55: return 1  # D
    return 0                        # E

def hitung_ips(krs: KRS, nilai_per_mk: dict[str, float]) -> float:
    total_bobot, total_sks = 0, 0
    for mk in krs.daftar_mk:
        n = nilai_per_mk.get(mk.kode)
        if n is None:
            continue
        mutu = konversi_mutu(n)
        total_bobot += mutu * mk.sks
        total_sks += mk.sks
    return (total_bobot / total_sks) if total_sks else 0.0

# Demo:
m = Mahasiswa("23111001", "ani yuli", "Informatika", ipk=3.5)

mk_teori1 = MataKuliahTeori("IF101", "Algoritma & Pemrograman", 3)
mk_teori2 = MataKuliahTeori("IF102", "Struktur Data", 3)
mk_prak   = MataKuliahPraktikum("IF103", "Praktikum Struktur Data", 2)

krs = KRS(m)
krs.tambah_mk(mk_teori1)
krs.tambah_mk(mk_teori2)
krs.tambah_mk(mk_prak)

# Komponen nilai berbeda-beda, tapi kita panggil metode yang sama: nilai_akhir
komponen = {
    "IF101": {"uts": 85, "uas": 80, "tugas": 90},
    "IF102": {"uts": 70, "uas": 78, "tugas": 75},
    "IF103": {"praktikum": 82, "proyek": 88, "kehadiran": 95},
}

nilai_akhir_per_mk = rekap_nilai(krs, komponen)

print("Rekap Nilai Akhir:")
for mk in krs.daftar_mk:
    n = nilai_akhir_per_mk[mk.kode]
    print(f"- {mk.kode} {mk.nama:28s}: {n:.2f} (mutu {konversi_mutu(n)})")

ips = hitung_ips(krs, nilai_akhir_per_mk)
print(f"IPS: {ips:.2f}")

