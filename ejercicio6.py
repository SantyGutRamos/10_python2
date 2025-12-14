import math

def calcular_raiz_cuadrada(num):
    if num >= 0:
        return math.sqrt(num)
    return float('nan')

def calcular_valor_absoluto(num):
    return abs(num)

def calcular_e_elevado(num):
    return math.exp(num)

try:
    num_a = float(input("Ingrese un número para la Raíz Cuadrada (>= 0): "))
    num_b = float(input("Ingrese un número para el Valor Absoluto: "))
    num_c = float(input("Ingrese un número para la potencia de e: "))

    print(f"Raíz Cuadrada de {num_a}: {calcular_raiz_cuadrada(num_a):.2f}")
    print(f"Valor Absoluto de {num_b}: {calcular_valor_absoluto(num_b):.2f}")
    print(f"e^({num_c}): {calcular_e_elevado(num_c):.2f}")

except ValueError:
    print("ingrese numeros valido")