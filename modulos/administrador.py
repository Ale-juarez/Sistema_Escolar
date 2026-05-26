class administrador:

    def __init__(self, nombre, usuario, correo_electronico):
        self.nombre = nombre
        self.usuario = usuario
        self.correo_electronico = correo_electronico

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Usuario:", self.usuario)
        print("Correo electronico:", self.correo_electronico)