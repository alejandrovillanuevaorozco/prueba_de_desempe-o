from funciones import *
inventario={}
clave=0
inventario=create(inventario,clave)
print(inventario)

print("Actualización de estudiantes: ")
print("Por favor, primero busque el Id o nombre a actualizar... ")
id_actualizado=search_student(inventario)
if id_actualizado!="No se encontró el dato proporcionado":
    opcion="x"
    while opcion!="7":
        print("¿Que desea actualizar del estudiante?")
        opcion=input("1. Id del estudiante. "+
                "\n2. Nombre del estudiante. "+
                "\n3. Edad del estudiante. "+
                "\n4. Curso o programa del estudiante. "+
                "\n5. Estado del estudiante. "+
                "\n6. Actualizar todos los campos"+
                "\n7. Atras"+
                "\n Por favor ingrese la opción a elegir: ")
        for clave, producto in inventario.items():
            match opcion:
                case "1":
                    print("1")

                case "2":
                    if clave == id_actualizado:
                        message="Por favor ingrese el nuevo nombre del estudiante"
                        nombre=validate_field(message)
                        producto["nombre_estudiante"]=nombre
                case "3":
                    if clave == id_actualizado:
                        message="Por favor ingrese la nueva edad del estudiante"
                        edad=validate_numbers(message)
                        producto["edad_estudiante"]=edad
                case "4":
                    if clave == id_actualizado:
                        message="Por favor ingrese el nuevo curso o programa del estudiante"
                        curso=validate_field(message)
                        producto["curso_estudiante"]=curso
                case "5":
                    if clave == id_actualizado:
                        message="Por favor ingrese el nuevo estado del estudiante"
                        estado=validate_field(message)
                        producto["estado_estudiante"]=estado
                case "6":
                    if clave == id_actualizado:
                        message="Por favor ingrese el nuevo nombre del estudiante"
                        nombre=validate_field(message)
                        message="Por favor ingrese la nueva edad del estudiante"
                        edad=validate_numbers(message)
                        message="Por favor ingrese el nuevo curso o programa del estudiante"
                        curso=validate_field(message)
                        message="Por favor ingrese el nuevo estado del estudiante (Activo/Inactivo) "
                        estado=validate_field(message)
                        inventario[clave] = {"nombre_estudiante":nombre,"edad_estudiante":edad, "curso_estudiante":curso,"estado_estudiante":estado}
                case "7":
                    break
                case _:
                    print("Opcion invalida, por favor solo digite números del 1 al 7")
print(inventario)