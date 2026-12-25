from load_data import data

# def avg_price(data):
#     cnt = 0
#     sm = 0
#     for game in data:
#         if game['Price'] != 0:
#             cnt += 1
#             sm += game['Price']
#     return round(sm / cnt, 2)

# def most_pop_genre(data):
#     genres = {}
#     for game in data:
#         genre = game['Genre']
#         genres[genre] = genres.get(genre, 0) + game['Sells']
#     return max(genres, key=genres.get)

# def least_pop_genre_in_2010(data):
#     genres = {}
#     for game in data:
#         if game['Release date'].split(',')[1].strip() == '2010':
#             genre = game['Genre']
#             genres[genre] = genres.get(genre, 0) + game['Sells']
#     return min(genres, key=genres.get)

# def avg_genre_gains(data, genre):
#     cnt = 0
#     gain = 0
#     for game in data:
#         if game['Genre'] == genre:
#             cnt += 1
#             gain += game['Price'] * game['Sells']
#     return round(gain / cnt * 0.7)

# def avg_gain(data):
#     cnt = 0
#     gain = 0
#     for game in data:
#         cnt += 1
#         gain += game['Price'] * game['Sells']
#     return round(gain / cnt * 0.7)

# with open('results/answers.txt', 'w', encoding='utf-8') as file:
#     file.write(
# f'Строк в файле: {len(data)}\n\
# Средняя цена игры: {avg_price(data)}$\n\
# Самый популярный жанр: {most_pop_genre(data)}\n\
# Наименее популярный жанр в 2010: {least_pop_genre_in_2010(data)}\n\
# Средняя выручка жанра "Adventure": {avg_genre_gains(data, 'Adventure')}$\n\
# Средняя выручка жанра "Casual": {avg_genre_gains(data, 'Casual')}$\n\
# Средний доход с игры: {avg_gain(data)}$')



import numpy as np
np.set_printoptions(suppress=True, precision=2)

prices = [game['Price'] for game in data if game['Price'] != 0]
values = np.array(prices)
print(values.shape)
print(values.mean(), values.max())

above_average = values[values > values.mean()]
print(len(above_average))

prices_and_sells = [[game['Price'],game['Sells']] for game in data]
table = np.array(prices_and_sells)
print(table.shape)
print(table[:7,:2])