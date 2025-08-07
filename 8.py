"""8.Faça um Programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês.
 Calcule e mostre o total do seu salário no referido mês."""

h = float(input('Quantas Horas você trabalha no mês? ==>'))
g = float(input('Quanto você ganha por hora? ==>'))

tt = h * g
print(f'O total do salário no mês é: R$ {tt}')