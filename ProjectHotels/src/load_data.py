import csv
import analysis as an

with open('../data/hotel_bookings.csv') as csvfile:
    table = list(csv.DictReader(csvfile))

table = an.parse(table)

with open('../results/answers.txt', 'w', encoding='utf-8') as ans:
    ans.write(f'Прочитано строк: {len(table)}\n')
    ans.write(f'Среднее количество неотмененных броней в месяц: {an.average_bookings(table):.0f}\n')



