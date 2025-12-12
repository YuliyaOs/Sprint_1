world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}


# 1. Добавление в словарь новой пары ключ - значение
world_champions[2022] = 'Аргентина'


# 2. Функция show_w_champ выводит на экран всех чемпионов в формате год - страна
def show_w_champ():
    for y in world_champions:
        print(y, '-', world_champions[y])


show_w_champ()


# 3. Функция check_country проверяет страну на чемпионство
def check_country(country):
    if country in world_champions.values():
        print(country, 'cтановилась чемпионом мира по футболу в 21 веке!')
    else:
        print(country, 'не выигрывала чемпионат мира по футболу в 21 веке')


country = 'Италия'
check_country(country)
