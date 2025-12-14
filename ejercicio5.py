
mi_lista = ['uno', 'dos', 'tres', 'cuatro', 'cinco']
print(f"Lista: {mi_lista}")

while True:
    try:
        indice_str = input("Ingrese un índice para acceder a la lista: ")
        
        indice = int(indice_str)
        
        elemento = mi_lista[indice]
        
        print(f"El elemento en el índice {indice} es: {elemento}")
        break
    except ValueError:
        print("Error: Ingrese un valor numérico entero para el índice.")
    except IndexError:
        print(f"Error: El índice {indice} está fuera de rango. Debe ser entre 0 y {len(mi_lista) - 1}.")