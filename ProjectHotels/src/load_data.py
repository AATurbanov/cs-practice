import csv
import analysis as an
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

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

#Matpotlib

fig, ax = plt.subplots()
ax.plot([k[:3] for k in month.keys()], month.values(), marker='o')
ax.set_title("Бронирования по месяцам (2016 г)")
ax.set_xlabel("Месяц")
ax.set_ylabel("Количество броней")
fig.savefig("../charts/by_month.png", dpi=160, bbox_inches="tight")


meal = an.column(table, 'meal')
categories = list(set(meal))
fig, ax = plt.subplots()
ax.bar(categories, [dict(Counter(meal))[c] for c in categories])
ax.set_title("Питание")
ax.set_xlabel("Категория")
ax.set_ylabel("Количество, чел")
fig.savefig("../charts/by_category.png", dpi=160, bbox_inches="tight")

adults = an.adults(table)
fig, ax = plt.subplots()
ax.hist(adults)
ax.set_xlim(0, 5)
ax.set_title('Количество взрослых')
ax.set_xlabel('Количество чел.')
ax.set_ylabel('Количество броней')
fig.savefig("../charts/by_adults.png", dpi=160, bbox_inches="tight")

fig, ax = plt.subplots()
ax.scatter(['Взрослые', 'Дети'], [sum(np_table[:, 0]), sum(np_table[:, 1])])
ax.set_xlim(-1, 2)
ax.set_title('Взрослые и дети')
ax.set_ylabel('Количество, чел.')
fig.savefig("../charts/adults_children.png", dpi=160, bbox_inches="tight" )



