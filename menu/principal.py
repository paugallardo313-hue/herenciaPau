#Referencia de la clase
from clases.alumnos import Alumno
from clases.profesores import Profesor

def menu_principal():
    
    while True:
        print("**** Menú ****")
        print("1. Herencia simple")
        print("2. Herencia múltiple")
        print("3. Salir")
        op = int(input("Ingrese la opción deseada: "))
        match(op):
            case 1: 
                alumno = Alumno()
                alumno.leerDatosPersona()
                alumno.leerDatosAlumno()
                alumno.mostrarDatosPersona()
                alumno.mostrarDatosAlumno()
                
                prof = Profesor()
                prof.leerDatosProfesor()
                prof.leerDatosPersona()
                
            case 2:
                pass
            case 3: 
                print("Hasta luego")
                break
            case _:
                print("Dato inválido")