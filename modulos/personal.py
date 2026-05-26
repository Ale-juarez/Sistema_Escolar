class personal:

    def __init__(self, nombre, usuario, materias, horario, correo_electronico):
        self.nombre = nombre
        self.usuario = usuario
        self.materias = materias
        self.horario = horario
        self.correo_electronico = correo_electronico

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Usuario:", self.usuario)
        print("Materias:", self.materias)
        print("Horario:", self.horario)
        print("Correo electronico:", self.correo_electronico)