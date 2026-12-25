import numpy as np
from load_data import data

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