class super_administrador:

    def __init__(self, nombre, usuario):
        self.nombre = nombre
        self.usuario = usuario
       

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Usuario:", self.usuario)
 