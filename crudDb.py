import mysql.connector

class CrudDb:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host = 'localhost',
            user = 'root',
            password = '',
            database = 'db_puskesmas'
        )
#pegawai
    def simpanPegawai(self, ID, Nama, Telp, Alamat, Jabatan, Pass):
        alamat =  self.conn.cursor()
        alamat.execute("insert into data_pegawai (ID_Pegawai, Nama_Pegawai, No_Telp_Pegawai, Alamat_Peg, ID_Jabatan, Password) value(%s,%s,%s,%s,%s,%s)",(ID, Nama, Telp, Alamat, Jabatan, Pass))
        self.conn.commit()
        alamat.close

    def ubahPegawai(self, ID, Nama, Telp, Alamat, Jabatan, Pass):
        alamat = self.conn.cursor()
        alamat.execute("Update data_pegawai set Nama_Pegawai=%s, No_Telp_Pegawai=%s, Alamat_Peg=%s, ID_Jabatan=%s, Password=%s where ID_Pegawai=%s",(Nama, Telp, Alamat, Jabatan, Pass, ID))
        self.conn.commit()
        alamat.close()


    def hapusPegawai(self, ID):
        alamat = self.conn.cursor()
        alamat.execute("delete from data_pegawai where ID_Pegawai=%s",(ID,))
        self.conn.commit()
        alamat.close()

    def dataPegawai(self):
            """Retrieves all employee records."""
            alamat = self.conn.cursor(dictionary=True)
            query = "SELECT * FROM data_pegawai ORDER BY ID_Pegawai ASC"
            alamat.execute(query)
            record = alamat.fetchall()
            alamat.close()
            return record

    def CariPegawai(self,param):
        sql = "select * from data_pegawai where ID_Pegawai like %s or Nama_Pegawai like %s or No_Telp_Pegawai like %s or Alamat_Peg like %s or ID_Jabatan like %s or Password like %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql,[f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

#jabatan
    def simpanJabatan(self, ID, Nama, Level):
        alamat = self.conn.cursor()
        alamat.execute("insert into data_jabatan (ID_Jabatan, Nama_Jabatan, Level_Jabatan) value (%s,%s,%s)",(ID, Nama, Level))
        self.conn.commit()
        alamat.close()

    def ubahJabatan(self, ID, Nama, Level):
        alamat = self.conn.cursor()
        alamat.execute("Update data_jabatan set Nama_Jabatan=%s, Level_Jabatan=%s where ID_Jabatan=%s",(Nama, Level, ID))
        self.conn.commit()
        alamat.close()

    def hapusJabatan(self, ID):
        alamat = self.conn.cursor()
        alamat.execute("delete from data_jabatan where ID_Jabatan=%s",(ID,))
        self.conn.commit()
        alamat.close()

    def dataJabatan(self):
        """Retrieves all position records."""
        alamat = self.conn.cursor(dictionary=True)
        query = "SELECT * FROM data_jabatan ORDER BY ID_Jabatan ASC"
        alamat.execute(query)
        record = alamat.fetchall()
        alamat.close()
        return record

    def CariJabatan(self,param):
        sql = "select * from data_jabatan where ID_Jabatan like %s or Nama_Jabatan like %s or Level_Jabatan like %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql,[f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

#pasien
    def simpanPasien(self, ID, Wilayah, Pegawai, NamaIbu,NamaSuami, NamaAnak,Alamat,JK, BBL, KtpIbu, KtpSuami, Tgl):
        alamat = self.conn.cursor()
        alamat.execute("insert into data_pasien (ID_Pasien, ID_Wilayah, ID_Pegawai, Nama_Ibu, Nama_Suami, Nama_Anak, Alamat_Pasien, Jenis_Kelamin_Bayi, BBL, KTP_Ibu, KTP_Suami,  Tgl_Lahir) value (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(ID, Wilayah, Pegawai, NamaIbu,NamaSuami, NamaAnak,Alamat,JK, BBL, KtpIbu, KtpSuami, Tgl))
        self.conn.commit()
        alamat.close()

    def ubahPasien(self, ID, Wilayah, Pegawai, NamaIbu,NamaSuami, NamaAnak,Alamat,JK, BBL, KtpIbu, KtpSuami, Tgl):
        alamat = self.conn.cursor()
        alamat.execute("Update data_pasien set ID_Wilayah=%s, ID_Pegawai=%s, Nama_Ibu=%s, Nama_Suami=%s, Nama_Anak=%s, Alamat_Pasien=%s, Jenis_Kelamin_Bayi=%s, BBL=%s, KTP_Ibu=%s, KTP_Suami=%s,  Tgl_Lahir=%s where ID_Pasien=%s",(Wilayah, Pegawai, NamaIbu,NamaSuami, NamaAnak,Alamat,JK, BBL, KtpIbu, KtpSuami, Tgl, ID))
        self.conn.commit()
        alamat.close()

    def hapusPasien(self, ID):
        alamat = self.conn.cursor()
        alamat.execute("delete from data_pasien where ID_Pasien=%s",(ID,))
        self.conn.commit()
        alamat.close()

    def dataPasien(self):
        """Retrieves all patient records."""
        alamat = self.conn.cursor(dictionary=True)
        query = "SELECT * FROM data_pasien ORDER BY ID_Pasien ASC"
        alamat.execute(query)
        record = alamat.fetchall()
        alamat.close()
        return record

    def CariPasien(self,param):
        sql = "select * from data_pasien where ID_Pasien like %s or ID_Wilayah like %s or ID_Pegawai like %s or Nama_Ibu like %s or Nama_Suami like %s or Nama_Anak like %s or Alamat_Pasien like %s or Jenis_Kelamin_Bayi like %s or BBL like %s or KTP_Ibu like %s or KTP_Suami like %s or Tgl_Lahir like %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql,[f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

#wilayah
    def simpanWilayah(self, ID, Rw, Kelurahan):
        alamat = self.conn.cursor()
        alamat.execute("insert into data_wilayah (ID_Wilayah, nomor_RW, Nama_Kelurahan) value (%s,%s,%s)",(ID, Rw, Kelurahan))
        self.conn.commit()
        alamat.close()

    def ubahWilayah(self, ID, Rw, Kelurahan):
        alamat = self.conn.cursor()
        alamat.execute("Update data_wilayah set nomor_RW=%s, Nama_Kelurahan=%s where ID_Wilayah=%s",(Rw, Kelurahan, ID))
        self.conn.commit()
        alamat.close()

    def hapusWilayah(self, ID):
        alamat = self.conn.cursor()
        alamat.execute("delete from data_wilayah where ID_Wilayah=%s",(ID,))
        self.conn.commit()
        alamat.close()

    def dataWilayah(self):
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute("select * from data_wilayah order by ID_Wilayah asc")
        record = alamat.fetchall()
        alamat.close()
        return record

    def CariWilayah(self,param):
        sql = "select * from data_wilayah where ID_Wilayah like %s or Nama_Kelurahan like %s or nomor_RW like %s"
        alamat = self.conn.cursor(dictionary = True)
        alamat.execute(sql,[f"%{param}%", f"%{param}%", f"%{param}%"])
        record = alamat.fetchall()
        alamat.close()
        return record

#pemeriksaanAwal
    def simpanPemeriksaanAwal(self, ID, Lanjutan, Pasien, Pegawai,TglPeriksa, Kriteria,  ET, ALKI, BBTB, GolDarah, HamilKe, HB, Nifas, ImunisasiT, JarakHamil, JumlahAnak, KBPasca, KunjunganBalita, KunjunganBayi, LILAIMT, Resiko, Tensi, UmurHamil, Gakin):
        alamat = self.conn.cursor()
        alamat.execute("insert into riwayat_pemeriksaan_awal (ID_P_Awal, ID_P_Lanjutan, ID_Pasien, ID_Pegawai,Tanggal_Pemeriksaan,  Kriteria_Pasien, 4T, ALKI, BB_dan_TB, Gol_Darah, Hamil_Ke, HB, Ibu_Nifas, Imunisasi_T, Jarak_kehamilan, Jumlah_Anak, KB_Pasca_Persalinan, Kunjungan_Balita, Kunjungan_Bayi, LILA_IMT, Pendeteksi_Faktor_Resiko, TENSI_ROT_MAP, Umur_Kehamilan, Status_Gakin) value (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(ID, Lanjutan, Pasien, Pegawai,TglPeriksa, Kriteria,  ET, ALKI, BBTB, GolDarah, HamilKe, HB, Nifas, ImunisasiT, JarakHamil, JumlahAnak, KBPasca, KunjunganBalita, KunjunganBayi, LILAIMT, Resiko, Tensi, UmurHamil, Gakin))
        self.conn.commit()
        alamat.close()

    def ubahPemeriksaanAwal(self, ID, Lanjutan, Pasien, Pegawai,TglPeriksa, Kriteria,  ET, ALKI, BBTB, GolDarah, HamilKe, HB, Nifas, ImunisasiT, JarakHamil, JumlahAnak, KBPasca, KunjunganBalita, KunjunganBayi, LILAIMT, Resiko, Tensi, UmurHamil, Gakin):
        alamat = self.conn.cursor()
        alamat.execute("Update riwayat_pemeriksaan_awal set ID_P_Lanjutan=%s, ID_Pasien=%s, ID_Pegawai=%s,Tanggal_Pemeriksaan=%s,  Kriteria_Pasien=%s, 4T=%s, ALKI=%s, BB_dan_TB=%s, Gol_Darah=%s, Hamil_Ke=%s, HB=%s, Ibu_Nifas=%s, Imunisasi_T=%s, Jarak_kehamilan=%s, Jumlah_Anak=%s, KB_Pasca_Persalinan=%s, Kunjungan_Balita=%s, Kunjungan_Bayi=%s, LILA_IMT=%s, Pendeteksi_Faktor_Resiko=%s, TENSI_ROT_MAP=%s, Umur_Kehamilan=%s, Status_Gakin=%s where ID_P_Awal=%s",(Lanjutan, Pasien, Pegawai,TglPeriksa, Kriteria,  ET, ALKI, BBTB, GolDarah, HamilKe, HB, Nifas, ImunisasiT, JarakHamil, JumlahAnak, KBPasca, KunjunganBalita, KunjunganBayi, LILAIMT, Resiko, Tensi, UmurHamil, Gakin, ID))
        self.conn.commit()
        alamat.close()

    def hapusPemeriksaanAwal(self, ID):
        alamat = self.conn.cursor()
        alamat.execute("delete from riwayat_pemeriksaan_awal where ID_P_Awal=%s",(ID,))
        self.conn.commit()
        alamat.close()

#pemeriksaanLanjutan
    def simpanPemeriksaanLanjutan(self, ID, Pegawai, IdAwal, Kunjungan, Penolong, Status, BBL, JK, Nifas, KetHamil, Timbang, Imunisasi, KetMeninggal, KetBayi, TumbuhBalita, KetBalita, KunjunganKB, KetKb):
        alamat = self.conn.cursor()
        alamat.execute("insert into riwayat_pemeriksaan_lanjutan (ID_P_Lanjutan, ID_Pegawai, ID_P_Awal, Kunjungan_Ibu, Penolong_Persalinan, Status_Kelahiran, Berat_Badan_Lahir, Jenis_Kel_Bayi_Lahir, Kunjungan_Nifas, Ket_Kehamilan, Hasil_Penimbangan_Bayi, Imunisasi_Bayi, Ket_Meninggal, Ket_Bayi, Status_Pertumbuhan_Balita, Ket_Balita, Kunjungan_KB, Ket_KB) value (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(ID, Pegawai, IdAwal, Kunjungan, Penolong, Status, BBL, JK, Nifas, KetHamil, Timbang, Imunisasi, KetMeninggal, KetBayi, TumbuhBalita, KetBalita, KunjunganKB, KetKb))
        self.conn.commit()
        alamat.close()

    def ubahPemeriksaanLanjutan(self, ID, Pegawai, IdAwal, Kunjungan, Penolong, Status, BBL, JK, Nifas, KetHamil, Timbang, Imunisasi, KetMeninggal, KetBayi, TumbuhBalita, KetBalita, KunjunganKB, KetKb):
        alamat = self.conn.cursor()
        alamat.execute("Update riwayat_pemeriksaan_lanjutan set ID_Pegawai=%s, ID_P_Awal=%s, Kunjungan_Ibu=%s, Penolong_Persalinan=%s, Status_Kelahiran=%s, Berat_Badan_Lahir=%s, Jenis_Kel_Bayi_Lahir=%s, Kunjungan_Nifas=%s, Ket_Kehamilan=%s, Hasil_Penimbangan_Bayi=%s, Imunisasi_Bayi=%s, Ket_Meninggal=%s, Ket_Bayi=%s, Status_Pertumbuhan_Balita=%s, Ket_Balita=%s, Kunjungan_KB=%s, Ket_KB=%s where ID_P_Lanjutan=%s",(Pegawai, IdAwal, Kunjungan, Penolong, Status, BBL, JK, Nifas, KetHamil, Timbang, Imunisasi, KetMeninggal, KetBayi, TumbuhBalita, KetBalita, KunjunganKB, KetKb, ID))
        self.conn.commit()
        alamat.close()

    def hapusPemeriksaanLanjutan(self, ID):
        alamat = self.conn.cursor()
        alamat.execute("delete from riwayat_pemeriksaan_lanjutan where ID_P_Lanjutan=%s",(ID,))
        self.conn.commit()
        alamat.close()
