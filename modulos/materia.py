class materia: 
    def __init__(self, nombre, clave, profesor_asignado, horario):
        self.nombre = nombre
        self.clave = clave
        self.profesor_asignado = profesor_asignado  
        self.horario = horario

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Clave:", self.clave)
        print("Profesor asignado:", self.profesor_asignado.nombre) 
        print("Horario:", self.horario)