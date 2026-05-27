lado = float(input("Digite o valor do lado do quadrado: "))

def area(lado):
    calc = lado * lado
    return calc

resultado = area(lado)

print(f"A área do quadrado é: {resultado}")