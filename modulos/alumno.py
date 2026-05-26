class Alumno:

    def __init__(self, nombre, matricula, semestre,edad,carrera):
        self.nombre = nombre
        self.matricula = matricula
        self.semestre = semestre
        self.edad = edad
        self.carrera = carrera
        
    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Matrícula:", self.matricula)
        print("Semestre:", self.semestre)
        print("Edad:",self.edad)
        print("Carrera:",self.carrera)