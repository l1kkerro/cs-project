from load_data import games

line_counts = len(games)

def avg_price(games):
    cnt = 0
    sm = 0
    for game in games:
        if game['Price'] != 0:
            cnt += 1
            sm += game['Price']
    return round(sm / cnt, 2)
