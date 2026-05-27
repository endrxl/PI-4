num = int(input("Digite um número: "))

def contar_char(num):
    contador = 0

    if num == 0:
        return 1

    while (num > 0):
        num = num // 10
        contador += 1
    return contador

num_char = contar_char(num)

print(f"O número de dígitos no número {num} é {num_char}")