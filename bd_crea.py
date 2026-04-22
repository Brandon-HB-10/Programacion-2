#crea una base de datos
import sqlite3 as sql
def creaBD():
    con = sql.connect("Escuela.bd")
    con.commit()
    con.close()
if __name__ == "__main__":
    creaBD()