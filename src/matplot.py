import matplotlib.pyplot as plt
from load_data import data

def avg_price_by_year(data):
    years_prices = {}
    for game in data:
        price = game['Price']
        if price == 0:
            continue
        year = game['Release date'].split(', ')[-1]
        years_prices.setdefault(int(year), []).append(price)

    years_prices = dict(sorted(years_prices.items()))
    years = list(years_prices.keys())
    prices = list(years_prices.values())
    avg_price = []
    for price in prices:
        avg_price.append(round(sum(price) / len(price), 2))

    return [years, avg_price]

def games_by_year(data):
    years_games = {}
    for game in data:
        year = game['Release date'].split(', ')[-1]
        years_games[int(year)] = years_games.get(int(year), 0) + 1
    years_games = dict(sorted(years_games.items()))
    years = list(years_games.keys())
    games_cnt = list(years_games.values())
    return [years, games_cnt]

def game_prices(data):
    prices = []
    for game in data:
        if game['Price'] != 0:
            prices.append(game['Price'])
    return prices

def gains_by_years(data):
    years_gain = {}
    for game in data:
        sells = game['Sells']
        price = game['Price']
        year = game['Release date'].split(', ')[-1]
        years_gain.setdefault(int(year), []).append(price * sells * 0.7)
    years_gain = dict(sorted(years_gain.items()))
    years = list(years_gain.keys())
    gains = list(years_gain.values())
    gain_by_year = []
    for gain in gains:
        gain_by_year.append(sum(gain))
    return [years, gain_by_year]



years, avg_price = avg_price_by_year(data)

fig, ax = plt.subplots(figsize=(16,9))
ax.plot(years, avg_price, marker='o')
ax.set_title('Средняя цена игр')
ax.set_xlabel('Год')
ax.set_ylabel('Средняя цена')
fig.savefig('charts/avg_price_by_year.png', dpi=160, bbox_inches='tight')



years, games_cnt = games_by_year(data)

fig, ax = plt.subplots(figsize=(16,9))
bars = ax.bar(years, games_cnt)
ax.bar_label(bars)
ax.set_title('Количество игр выпущенных за год')
ax.set_xlabel('Год')
ax.set_ylabel('Количество игр')
ax.set_xticks(years)
fig.savefig("charts/games_by_year.png", dpi=160, bbox_inches="tight")



prices = sorted(game_prices(data))

fig, ax = plt.subplots(figsize=(16,9))
ax.hist(prices,bins=20, range=(0.5,100))
ax.set_title('Цены игр')
ax.set_xlabel('Цена, $')
ax.set_ylabel('Число игр')
ax.set_xlim(0.5, 100)
fig.savefig('charts/game_prices.png', dpi=160, bbox_inches='tight')



years, gain_by_year = gains_by_years(data)

fig, ax = plt.subplots(figsize=(16,9))
ax.scatter(years, gain_by_year)
ax.set_title('Заработок с игр за год')
ax.set_xlabel('Год')
ax.set_ylabel('Сумма дохода, $100M')
ax.set_xticks(years)
fig.savefig('charts/gains_by_years.png', dpi=160, bbox_inches='tight')