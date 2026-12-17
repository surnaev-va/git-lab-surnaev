# Задание 1: словарь из 7 пар (Фирма - год основания)
d = {
    'Сбербанк': 1841,
    'Газпром': 2012,
    'Лукойл': 1934,
    'Магнит': 1989,
    'Т-Банк': 2017,
    'Альфа Банк': 2004,
    'Кока-Кола': 1958
}

# Задание 2: список ключей, построчный вывод и поиск фирмы
d_list = list(d.keys())
print(d_list)

for firm, year in d.items():
    print(firm, year)

search_firm = input('Введите название фирмы: ')
if search_firm in d:
    print(search_firm, d[search_firm])
else:
    print('Такой фирмы нет')
