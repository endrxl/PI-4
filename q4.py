num = int(input("Digite um número: "))

def numero_perfeito(num):

    soma = 0

    for n in range (1, num):
        if (num % n == 0):
            soma += n
    if soma == num:
        return "perfeito"
    else:
        return "não perfeito"

resultado = numero_perfeito(num)

print(f"O número {num} é um número {resultado}!")