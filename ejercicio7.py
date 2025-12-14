nombre_archivo = "terminos.txt"

nombre = input("Ingrese su nombre: ")
edad = input("Ingrese su edad: ")

linea_datos = f'Nombre: "{nombre}", Edad: "{edad}"\n'

try:
    with open(nombre_archivo, "a") as file:
        file.write(linea_datos)
    print(f"Datos guardados exitosamente en {nombre_archivo}.")
except Exception as e:
    print(f"Ocurrio un error al escribir en el archivo: {e}")