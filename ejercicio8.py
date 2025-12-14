import os
nombre_archivo = "terminos.txt"
registros_encontrados = 0

if not os.path.exists(nombre_archivo):
    try:
        with open(nombre_archivo, "w") as f:
            f.write('Nombre: "Ejemplo", Edad: "20"\n')
        print(f"Se ha creado un archivo '{nombre_archivo}' de ejemplo para la lectura.")
    except:
        pass

try:
    with open(nombre_archivo, "r") as file:
        print(f"\nContenido de {nombre_archivo}:")
        for linea in file:
            print(linea.strip())
            registros_encontrados += 1

    print(f"\nTotal de registros de usuarios en el archivo: {registros_encontrados}")

except FileNotFoundError:
    print(f"Error: El archivo '{nombre_archivo}' no fue encontrado.")
finally:
    if os.path.exists(nombre_archivo):
        os.remove(nombre_archivo)