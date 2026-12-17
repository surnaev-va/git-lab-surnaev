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
print('Список всех ключей:', d_list)

print('\nСодержимое словаря:')
for firm, year in d.items():
    print(f'{firm}: {year}')

search_firm = input('\nВведите название фирмы для поиска: ')
if search_firm in d:
    print(f'Год основания {search_firm}: {d[search_firm]}')
else:
    print('Такой фирмы нет')

# Задание 3: поменять местами ключи и значения
new = {}
for firm, year in d.items():
    if year not in new:
        new[year] = []
    new[year].append(firm)

print('\nИнвертированный словарь (год -> фирмы):')
for year, firm_list in new.items():
    print(f'{year}: {firm_list}')
