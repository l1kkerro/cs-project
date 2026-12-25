from load_data import data

line_counts = len(data)

def avg_price(data):
    cnt = 0
    sm = 0
    for game in data:
        if game['Price'] != 0:
            cnt += 1
            sm += game['Price']
    return round(sm / cnt, 2)

def most_pop_genre(data):
    genres = {}
    for game in data:
        genre = game['Genres']
        genres[genre] = genres.get(genre, 0) + game['Sells']
    return max(genres, key=genres.get)

