num1 = float(input("Insira o primeiro valor:"))
num2 = float(input("Insira o segundo valor:"))

def multiplicar(num1, num2):
    resultado = num1 * num2
    return resultado

resultado = multiplicar(num1,num2)

print(f"{num1} * {num2} =  {resultado}")