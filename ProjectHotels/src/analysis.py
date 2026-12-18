def parse(table: list) -> list:
    for record in table:
        for k, v in list(record.items())[:11]:
            if v == 'NULL' or v == 'NA':
                table.remove(record)

    return table
