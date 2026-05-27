num = int(input("Digite um número: "))

def contar_divisiveis_por_5(num):
    contador = 0

    for i in range(1, num+1):
        if (i % 5 == 0):
            contador += 1

    return contador

resultado = contar_divisiveis_por_5(num)

print(resultado)