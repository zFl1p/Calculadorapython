#Dados do User
Num1 = float(input('Digite o primeiro número: '))
Num2 = float(input('Digite o segundo número: '))

#Calculadora
print('\nEscolha a operação matemática abaixo: ')
print('1 - Soma')
print('2 - Subtração')
print('3 - Multiplicação')
print('4 - Divisão')

Op = int(input('Escolha a operação: '))

#Condicionais
if Op == 1:
    resultado = Num1 + Num2
    print(f'O resultado da soma é: {resultado}')

elif Op == 2:
    resultado = Num1 - Num2
    print(f'O resultado da subtração é: {resultado}')

elif Op == 3:
    resultado = Num1 * Num2
    print(f'O resultado da multiplicação é: {resultado}')

elif Op == 4:
    if Num2 != 0:
        resultado = Num1 / Num2
        print(f'O resultado da divisão é: {resultado}')
    else:
        print('Erro: Divisão por zero não permitida')
else:
    print('Operação inválida! Por favor escolha um número de 1 a 4.')
