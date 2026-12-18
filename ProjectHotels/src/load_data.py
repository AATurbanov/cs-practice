import csv
import analysis as an
import numpy as np

with open('../data/hotel_bookings.csv') as csvfile:
    table = list(csv.DictReader(csvfile))

table = an.parse(table)
max_week = an.max_bookings(table)
resort_city_hotels = an.resort_city(table)
month = an.month_bookings(table)
with open('../results/answers.txt', 'w', encoding='utf-8') as ans:
    ans.write(f'Прочитано строк: {len(table)}\n')
    ans.write(f'Среднее количество неотмененных броней в месяц: {an.average_bookings(table):.0f}\n')
    ans.write(f'Наибольший спрос на бронирование: в {max_week[0]} неделю ({max_week[1]} заявок в 2016 году)\n')
    ans.write(f'Бронирования по месяцам (2016 г):\n')
    for m in month.items():
        ans.write(f'{m[0]}: {m[1]}\n')
    ans.write(f'Количество броней в курортном отеле: {resort_city_hotels["Resort Hotel"]}\n')
    ans.write(f'Количество броней в городском отеле: {resort_city_hotels["City Hotel"]}\n')
    ans.write(f'Доля отмененных броней: {an.canceled_bookings(table):.2f}%\n')

#NumPy
lead_time = an.column(table, 'lead_time', dtype=int)
#Столбец количества дней между бронью и заездом
values = np.array(lead_time) # числа из выбранного столбца
print(values.shape) # сколько в массиве значений
print(values.mean(), values.max()) # среднее и максимум

above_average = values[values > values.mean()]
print(len(above_average)) # сколько значений выше среднего

#Количество взрослых и детей
np_table = np.array([an.column(table, 'adults', dtype=int), an.column(table, 'children', dtype=int)])
np_table = np_table.T
print(np_table.shape)
print(np_table[:3, :2])




