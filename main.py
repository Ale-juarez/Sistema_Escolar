#FROM
from modulos.alumno import Alumno
from modulos.materia import materia
from modulos.calificacion import calificacion
from modulos.personal import personal
from modulos.administrador import administrador
from modulos.super_administrador import super_administrador
from modulos.usuario import usuario

#OBJETOS

Alumno1 = Alumno("Avril", "12345", 2, 18, "Ingenieria en sistemas")
personal1 = personal("Juan Perez", "juanp", "Programacion", "8:00 AM - 10:00 AM", "juan@gmail.com")

# CLASES LIGADAS

materia1 = materia("Programacion", 122, personal1, "10:00 A 11:00")
calificacion1 = calificacion(95, 1, Alumno1, materia1)

#OBJETOS

admin1 = administrador("Carlos Lopez", "carlosadmin", "carlos@gmail.com")
superadmin1 = super_administrador("Avril", "superadmin")
usuario1 = usuario(101, "Administrador")

# MOSTRAR DATOS

print("---------- DATOS DEL ALUMNO ----------")
Alumno1.mostrar_datos()

print("\n---------- DATOS DE LA MATERIA ----------")
materia1.mostrar_datos()

print("\n---------- DATOS DE LA CALIFICACIÓN ----------")
calificacion1.mostrar_calificacion()
print("\n--- DATOS DEL PERSONAL ---")
personal1.mostrar_datos()

print("\n---------- DATOS DEL ADMINISTRADOR ----------")
admin1.mostrar_datos()

print("\n------DATOS DEL SUPER ADMINISTRADOR ----------")
superadmin1.mostrar_datos()

print("\n---------- DATOS DEL USUARIO ----------")
usuario1.mostrar_datos()
