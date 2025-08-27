#código para calcular a formula de bhaskara

a = float(input('Insira o número presente no a: '))
b = float(input('Insira o número presente no b: '))
c = float(input('Insira o número presente no c: '))

delta = (b*b) - (4 * a * c)
x1 = (-b + delta ** (1/2)) / (2 * a)
x2 = (-b - delta ** (1/2)) / (2 * a)
print('Seu delta é: ', delta)
print('Seu x1 é: ', x1)
print('seu x2 é: ', x2)