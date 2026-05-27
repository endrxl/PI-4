frase = str(input("Digite uma frase: "))

def verificar_palindromo(frase):
    frase = frase.replace(" ", "")

    if (frase == frase[::-1]):
        return "é um palíndromo"
    else:
        return "não é um palíndromo"

resultado = verificar_palindromo(frase)

print(f'A frase "{frase}" {resultado}')