import sqlite3 as sql

def creatabla():
    con = sql.connect("Escuela.bd")
    cursor = con.cursor()
    cursor.execute(
        """CREATE TABLE alumnos(
            nombre text, edad interger, telefono integer)"""
    )
    con.commit()
    con.close()
if __name__ == "__main__":
    creatabla()