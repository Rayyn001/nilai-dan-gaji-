class Mahasiswa:
    def __init__(self, nama, npm):
        self.nama = nama
        self.npm = npm
        
    def daftar_nilai(self):
        self.__nilai = [] 
        
    def nilai(self, nilai):
        self.__nilai.append(nilai)
        
    def rata_rata_nilai(self):
        if len(self.__nilai) == 0:
            return 0
        return sum(self.__nilai) / len(self.__nilai)
    
    def tampil_data(self):
        print(f"Nama : {self.nama}\nNPM  : {self.npm}\nNilai : {self.__nilai}")
        
mhs = Mahasiswa("Rayyan", "5240411126")

mhs.daftar_nilai()    
mhs.nilai(83)
mhs.nilai(90)
mhs.nilai(85)

mhs.tampil_data()
rata = mhs.rata_rata_nilai()
print(f"rata-rata Nilai : {rata}")


