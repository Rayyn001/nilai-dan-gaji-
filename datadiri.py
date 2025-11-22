class Mahasiswa:
    def __init__(self, nama, _jurusan, __npm):
        self.nama = nama
        self._jurusan = _jurusan
        self.__npm = __npm

    def deskripsi_diri(self):
        print(f"Nama saya {self.nama}, saya dari jurusan {self._jurusan}, dengan NPM {self.__npm}.")

mhs = Mahasiswa("Rayyan Indra Mardhani", "Informatika", "5240411126")
mhs.deskripsi_diri()
