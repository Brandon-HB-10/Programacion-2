import sqlite3 as sql

def insertar(nombre,edad,telefono):
    con = sql.connect("Escuela.bd")
    cursor = con.cursor()
    consul = f"INSERT INTO alumnos VALUES ('{nombre}',{edad},{telefono})"
    cursor.execute(consul)
    con.commit()
    con.close()
if __name__ == "__main__":
    #insertar("Juan", 20, 123456789)
    insertar("Maria", 22, 987654321)