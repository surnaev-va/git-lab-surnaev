import math

z = float(input('Введите значение z: '))
if z == 0:
    r = 3 * z + z
elif z > 0:
    r = z ** 2 - math.cos(z)
else:
    r = 2 * (z ** 3) - 4
print('Результат:', r)
