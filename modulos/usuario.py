class usuario:

    def __init__(self, id_usuario,rol):
        self.id_usuario = id_usuario
        self.rol = rol

    def mostrar_datos(self):
        print("ID:", self.id_usuario)
        print("Rol:",self.rol)