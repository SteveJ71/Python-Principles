# Canonical Coin System — greedy change-making.
#
# Given an amount, find the minimum number of coins needed using the
# greedy algorithm: always pick the largest coin that fits.
#
# This works optimally for canonical coin systems (like most real currencies)
# where the greedy choice always leads to an optimal solution.
# It does NOT always work for arbitrary coin denominations.
#
# Available denominations (in cents): 1, 2, 5, 10, 20, 50, 100, 200

COINS = [200, 100, 50, 20, 10, 5, 2, 1]


def make_change(amount):
    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin
    return result


def display(amount, breakdown):
    total_coins = sum(breakdown.values())
    print(f'Amount: ${amount / 100:.2f}')
    print(f'Minimum coins: {total_coins}')
    for coin, count in sorted(breakdown.items(), reverse=True):
        label = f'${coin // 100}' if coin >= 100 else f'{coin}c'
        print(f'  {label} × {count}')


if __name__ == '__main__':
    while True:
        try:
            dollars = float(input('Enter amount in dollars (e.g. 3.87): $'))
            if dollars < 0:
                raise ValueError
            amount = round(dollars * 100)
            break
        except ValueError:
            print('Incorrect input, try again.')

    breakdown = make_change(amount)
    print()
    display(amount, breakdown)
