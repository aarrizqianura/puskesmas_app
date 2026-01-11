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
