import math

# Задача 1: вычисление кусочной функции f(z)
z = float(input('Введите значение z: '))
if z == 0:
    r = 3 * z + z
elif z > 0:
    r = z ** 2 - math.cos(z)
else:
    r = 2 * (z ** 3) - 4
print('Результат:', r)

# Задача 2: вычисление функции y по трем ветвям
a = float(input('Введите значение a: '))
b = float(input('Введите значение b: '))
x = float(input('Введите значение x: '))
n = float(input('Введите значение n: '))

z = math.log(abs(b * (x ** 3) + 1.8))
print('Переменная z равна:', z)

if a ** 3 < x <= b:
    y = math.log(abs(b * z * x)) + z * (a ** 2.5)
    b1 = 'первой'
elif x > b:
    y = a * (x ** 2) + b * (z ** a) + (math.sin(z * x)) ** 2
    b1 = 'второй'
else:
    y = math.cos(a * x + b) + math.log(abs(z * x))
    b1 = 'третьей'

print('Вычисления проводились по ветви', b1, ':', y)
