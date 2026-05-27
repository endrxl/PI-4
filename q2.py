num = float(input("Digite o número que você quer tirar a raíz:"))
ind = float(input("Digite o índice da raíz:"))

def calc_raiz(num, ind):
    radic = num ** (1/ind)
    return radic

radic = calc_raiz(num, ind)

print(f"A raiz {ind}ª do número {num} é: {radic}")