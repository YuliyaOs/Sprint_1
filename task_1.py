
# Функция time_minutes считает и выводит на экран общее количество минут в переданной ей строке
def time_minutes(time_str):
    time_list = time_str.replace(' ', ',').split(',')
    minutes = 0
    for t in time_list:
        if 'h' in t:
            minutes += int(t[:-1])*60
        elif 'm' in t:
            minutes += int(t[:-1])
        elif 's' in t:
            minutes += int(t[:-1])/60

    print('Итого:', int(minutes), 'минут')


time_str = '1h 45m,360s,25m,30m 120s,2h 60s'

time_minutes(time_str)
