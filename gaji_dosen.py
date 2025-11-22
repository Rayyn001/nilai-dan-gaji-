class Dosen:
    def __init__(self, nama, nidn, gaji ):
        self.nama = nama
        self._nidn = nidn
        self.__gaji = gaji
    
    def get_gaji(self):
        return self.__gaji
    
    def set_gaji(self,gaji_baru):
        self.__gaji = gaji_baru
        
    def tampil_data(self):
        print(f"Nama: {self.nama}\nnidn: {self._nidn}\ngaji: {self.__gaji}")
    
dosen1 = Dosen("Rayyan","0411", "5000000")
dosen2 = Dosen("Indra", "53402", "5200000" )

dosen1.tampil_data()

dosen1.set_gaji("6000000")
print("\nSetelah gaji diubah:")
dosen1.tampil_data()
