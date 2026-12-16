import math
import random

# Задание 1: точки между концентрическими сферами
m = []
for i in range(10):
    x = random.randint(0, 10)
    y = random.randint(0, 10)
    z = random.randint(0, 10)
    m.append([x, y, z])
print(m)

count = 0
k = []
r1 = float(input('Внутренний радиус: '))
r2 = float(input('Внешний радиус: '))

for i in range(10):
    x = m[i][0]
    y = m[i][1]
    z = m[i][2]
    d = math.sqrt(x ** 2 + y ** 2 + z ** 2)
    if r1 < d < r2:
        k.append(i + 1)
        count += 1

print(k, count)
