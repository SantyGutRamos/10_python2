import json
import os

datos_json_inicial = """
[
  {"nombre": "Ana", "edad": 25, "pais": "Perú"},
  {"nombre": "Luis", "edad": 32, "pais": "Argentina"},
  {"nombre": "María", "edad": 29, "pais": "Perú"},
  {"nombre": "Carlos", "edad": 41, "pais": "Chile"}
]
"""
nombre_json_entrada = "usuarios.json"
nombre_json_salida = "peruanos.json"


try:
    with open(nombre_json_entrada, "w") as f:
        f.write(datos_json_inicial)

    with open(nombre_json_entrada, "r") as f:
        usuarios = json.load(f)

    peruanos = [usuario for usuario in usuarios if usuario['pais'] == 'Perú']

    with open(nombre_json_salida, "w") as f:
        json.dump(peruanos, f, indent=4)

    cantidad_filtrada = len(peruanos)
    print(f"usuarios de peru regitrados {nombre_json_salida}.")
    print(f"Cantidad de usuarios filtrados: {cantidad_filtrada}")

except FileNotFoundError:
    print(f"Error: No se encontro el archivo {nombre_json_entrada}.")
except json.JSONDecodeError:
    print(f"Error: El archivo {nombre_json_entrada} no contiene JSON válido.")
except Exception as e:
    print(f"Ocurrió un error: {e}")

finally:
    if os.path.exists(nombre_json_entrada):
        os.remove(nombre_json_entrada)
    if os.path.exists(nombre_json_salida):
        os.remove(nombre_json_salida)