"""ATM Simulator

Este programa simula o funcionamento de um caixa eletronico (ATM). Ele pergunta
ao usuario qual sera o valor a ser sacado (numero inteiro) e informa quantas
notas de cada valor serao necessarias para compor o valor solicitado.
"""

print("=" * 30)
print("{:^30}".format("Bem-vindo ao ATM Simulator"))
print("=" * 30)

valor = int(input("Digite o valor a ser sacado: R$ "))

if valor <= 0:
    print("Digite um valor inteiro maior que zero.")
else:
    total = valor
    cedula = 50
    total_cedulas = 0

    while True:
        if total >= cedula:
            total -= cedula
            total_cedulas += 1
        else:
            if total_cedulas > 0:
                print(f"Total de {total_cedulas} cedulas de R$ {cedula}.")

            if cedula == 50:
                cedula = 20
            elif cedula == 20:
                cedula = 10
            elif cedula == 10:
                cedula = 1

            total_cedulas = 0

            if total == 0:
                break
print('='*30)
print('Saque Realizado com Sucesso!')
