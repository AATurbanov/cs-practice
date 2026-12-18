def parse(table: list) -> list:
    for record in table:
        for k, v in list(record.items())[:11]:
            if v == 'NULL' or v == 'NA':
                table.remove(record)

    return table

def average_bookings(table: list) -> float: #Среднее количество неотмененных броней
    years = {}
    for record in table:
        if record['is_canceled'] == '0':
            if record['arrival_date_year'] not in years:
                years[record['arrival_date_year']] = [0, set()]

            years[record['arrival_date_year']][0] += 1
            years[record['arrival_date_year']][1].add(record['arrival_date_month'])

    result = 0
    for year in years:
        result += years[year][0] / len(years[year][1])

    return result

def max_bookings(table: list) -> tuple: #Неделя с наибольшим числом броней
    weeks = {}
    for record in table:
        if record['arrival_date_year'] == '2016':  #Сравниваются только недели 2016 года потому, что
                                                   # это единственный год в котором данные есть на все 12 месяцев
            if record['arrival_date_week_number'] not in weeks:
                weeks[record['arrival_date_week_number']] = 0

            weeks[record['arrival_date_week_number']] += 1

    return max(weeks.items(), key=lambda item: item[1])

def month_bookings(table: list) -> dict: #Брони по месяцам
    months = {}
    for record in table:
        if record['arrival_date_year'] == '2016':
            if record['arrival_date_month'] not in months:
                months[record['arrival_date_month']] = 0

            months[record['arrival_date_month']] += 1

    return months

def resort_city(table: list) -> dict: #Брони в курортных и городских отелях
    result = {'Resort Hotel': 0, 'City Hotel': 0}
    for record in table:
        if record['hotel'] == 'Resort Hotel':
            result['Resort Hotel'] += 1
        if record['hotel'] == 'City Hotel':
            result['City Hotel'] += 1

    return result

def canceled_bookings(table: list) -> float: #Процент отмененных броней
    canceled_bookings = 0
    for record in table:
        if record['is_canceled'] == '1':
            canceled_bookings += 1

    return canceled_bookings / len(table) * 100

def column(table: list, column_name: str, dtype=None) -> list: #Столбец ввиде списка
    column = []
    for record in table:
        column.append(record[column_name])

    if dtype is not None:
        column = list(map(dtype, column))

    return column

def adults(table: list) -> list:
    adults = []
    for record in table:
        if record['is_canceled'] == '0':
            adults.append(int(record['adults']))

    return adults