import csv

games = []

with open('data/games.csv', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=',')
    
    for row in reader:
        clean_row = {
            'Release date': row['Release date'],
            'Sells': int(row['Sells']),
            'Price': float(row['Price'].replace(',', '.')),
            'Genres': row['Genres']
        }
        games.append(clean_row)
