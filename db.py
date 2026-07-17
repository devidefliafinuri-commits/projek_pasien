import mysql.connector

def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rsaplikasi_db"
    )
def get_connection(self):
        try:
            conn = mysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.db,
                cursorclass=mysql.cursors.DictCursor
            )
            return conn
        except Exception as e:
            print('Koneksi basis data gagal:', e)
            return None

