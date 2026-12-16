"""LC 121 Best Time to Buy and Sell Stock (Easy). Pattern: Sliding window.

prices[i] is a stock's price on day i. Choose one day to buy and a later day
to sell. Return the maximum profit, or 0 if no profit is possible.

Example: [7, 1, 5, 3, 6, 4] -> 5  (buy at 1, sell at 6)
Example: [7, 6, 4, 3, 1] -> 0     (prices only fall)
"""


def max_profit_brute(prices: list[int]) -> int:
    """Try every buy day with every later sell day. Time O(n^2), space O(1)."""
    best = 0
    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            best = max(best, prices[sell] - prices[buy])
    return best


def max_profit(prices: list[int]) -> int:
    """Window: left = buy day, right = sell day. Time O(n), space O(1)."""
    left, best = 0, 0
    for right in range(1, len(prices)):
        if prices[right] < prices[left]:  # cheaper buy day: old one can never win
            left = right
        else:
            best = max(best, prices[right] - prices[left])
    return best


def max_profit_min_so_far(prices: list[int]) -> int:
    """Same idea: remember the cheapest price so far. Time O(n), space O(1)."""
    min_price, best = float("inf"), 0
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best


if __name__ == "__main__":
    cases = [
        ([7, 1, 5, 3, 6, 4], 5),         # basic
        ([7, 6, 4, 3, 1], 0),            # prices only fall: no profit
        ([5], 0),                        # one day: can't sell after buying
        ([1, 2], 1),                     # smallest profitable case
        ([3, 3, 3], 0),                  # flat prices
        ([2, 4, 1], 2),                  # new low comes after the best sale
        ([2, 1, 2, 1, 0, 1, 2], 2),      # several lows; best uses the last one
    ]
    for prices, expected in cases:
        assert max_profit_brute(prices) == expected, prices
        assert max_profit(prices) == expected, prices
        assert max_profit_min_so_far(prices) == expected, prices
    print("All tests passed")
