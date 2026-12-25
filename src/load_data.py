import csv

games = []

with open('data/games.csv', mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=',')
    
    for row in reader:
        clean_row = {
            'Release date': row['Release date'],
            'Estimated owners': int(row['Estimated owners']),
            'Initial price': float(row['Initial price'].replace(',', '.')),
            'Genres': row['Genres']
        }
        games.append(clean_row)

print(len(games))