import math
import random

# Задание 1: точки между концентрическими сферами
m = []
for i in range(10):
    x = random.randint(0, 10)
    y = random.randint(0, 10)
    z = random.randint(0, 10)
    m.append([x, y, z])
print('Массив координат:', m)

count = 0
k = []
r1 = float(input('Внутренний радиус: '))
r2 = float(input('Внешний радиус: '))

for i in range(10):
    x, y, z = m[i][0], m[i][1], m[i][2]
    d = math.sqrt(x ** 2 + y ** 2 + z ** 2)
    if r1 < d < r2:
        k.append(i + 1)
        count += 1

print('Номера строк:', k, 'Количество:', count)

# Задание 2: разность максимума и минимума по столбцам матрицы 3x7
m = []
for i in range(3):
    r = [random.randint(1, 50) for j in range(7)]
    m.append(r)

for i in range(3):
    print(m[i])

t = random.randint(10, 20)
flag = 0

for j in range(7):
    x1, x2, x3 = m[0][j], m[1][j], m[2][j]
    max1 = max(x1, x2, x3)
    min1 = min(x1, x2, x3)
    d = max1 - min1
    print('Столбец', j, 'разность:', d)
    if d > t:
        print('Превышен порог T:', d)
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
        total_sum += num
    m.append(r)

for i in range(n):
    m_ii = m[i][i]
    flag = True
    for j in range(n):
        if i != j and m_ii <= m[i][j]:
            flag = False
    x.append(1 if flag else 0)

for i in range(n):
    print(m[i])
print('Сумма элементов:', total_sum)
print('Массив X:', x)
