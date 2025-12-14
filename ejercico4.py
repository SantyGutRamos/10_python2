
while True:
    try:
        numero_str = input("Ingrese un numero entero: ")
        numero = int(numero_str)
    
        cuadrado = numero ** 2
        print(f"El número ingresado es {numero} y su cuadrado es {cuadrado}.")
        break
    except ValueError:
        print("valor no admitido.intentar denuevo")