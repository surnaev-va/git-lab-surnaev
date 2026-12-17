import math

z = float(input('Введите значение z: '))
if z == 0:
    r = 3 * z + z
elif z > 0:
    r = z ** 2 - math.cos(z)
else:
    r = 2 * (z ** 3) - 4
print('Результат:', r)

a = float(input('Введите значение a: '))
b = float(input('Введите значение b: '))
x = float(input('Введите значение x: '))
n = float(input('Введите значение n: '))
z = math.log(abs(b * (x ** 3) + 1.8))
print('Переменная z равна:', z)
