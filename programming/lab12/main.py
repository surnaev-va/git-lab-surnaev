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

# Задание 2: разность максимума и минимума по столбцам матрицы 3x7
m = []
for i in range(3):
    r = []
    for j in range(7):
        r.append(random.randint(1, 50))
    m.append(r)

for i in range(3):
    print(m[i])

t = random.randint(10, 20)
flag = 0

for j in range(7):
    x1 = m[0][j]
    x2 = m[1][j]
    x3 = m[2][j]
    if x1 >= x2 and x1 >= x3:
        max1 = x1
    elif x2 >= x1 and x2 >= x3:
        max1 = x2
    else:
        max1 = x3
    if x1 <= x2 and x1 <= x3:
        min1 = x1
    elif x2 <= x1 and x2 <= x3:
        min1 = x2
    else:
        min1 = x3
    d = max1 - min1
    print('Столбец', j, d)
    if d > t:
        print(d)
        flag = 1
        break

if flag == 0:
    print('Рассмотрен весь двумерный массив')

# Задание 3: сравнение элементов строк с главной диагональю
n = int(input('Введите размер матрицы n: '))
m = []
x = []
total_sum = 0
print('Введите элементы матрицы:')

for i in range(n):
    r = []
    for j in range(n):
        num = int(input(f'Элемент [{i}][{j}]: '))
        r.append(num)
        total_sum = total_sum + num
    m.append(r)

for i in range(n):
    m_ii = m[i][i]
    flag = True
    for j in range(n):
        if i != j:
            if m_ii <= m[i][j]:
                flag = False
    if flag == True:
        x.append(1)
    else:
        x.append(0)

for i in range(n):
    print(m[i])
print(total_sum)
print(x)
