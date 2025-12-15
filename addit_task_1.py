
types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}


# Функция del_double удаляет дубли из списков с тикетами
def del_double(tickets):
    list = []
    for k in tickets:
        new = []
        for l in tickets[k]:
            if l not in list:
                list.append(l)
                new.append(l)
        tickets[k] = new


del_double(tickets)


# Функция tickets_by_type связывает уровень критичности со списком уникальных тикетов
def tickets_by_type(types, tickets):
    tickets_by_type = {}
    for k in types:
        tickets_by_type[types[k]] = tickets[k]
    return tickets_by_type


print(tickets_by_type(types, tickets))
