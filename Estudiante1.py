class Estudiante():


    def __init__(self,):
            self.num_control = 0
            self.nombre = " "

    def leerNumcontrol(self, num):
            self.num_control = num
    def leerNombre(self, nom):
            self.nombre = nom

    def __str__(self):
            return f"Numero de control: {self.num_control} \nNombre:{self.nombre}"