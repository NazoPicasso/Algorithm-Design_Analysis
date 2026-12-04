import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)


def unbounded_knapsack(max_capacity, item_weights, item_profits):
    """Bottom-up DP for the unbounded knapsack. Returns (max_profit, dp_table)."""
    item_count = len(item_weights)
    dp = [[0] * (max_capacity + 1) for _ in range(item_count + 1)]
    for item in range(1, item_count + 1):
        w, p = item_weights[item - 1], item_profits[item - 1]
        for cap in range(1, max_capacity + 1):
            if w <= cap:
                dp[item][cap] = max(dp[item - 1][cap], dp[item][cap - w] + p)
            else:
                dp[item][cap] = dp[item - 1][cap]
    return dp[item_count][max_capacity], dp


def run(title, weights, profits, capacity):
    max_profit, table = unbounded_knapsack(capacity, weights, profits)
    rows = ["No Item"] + [f"Item {i + 1} (W={w}, P={p})"
                          for i, (w, p) in enumerate(zip(weights, profits))]
    cols = [f"C={c}" for c in range(capacity + 1)]
    print(f"\n### {title}: Dynamic Programming Table ###")
    print(pd.DataFrame(table, index=rows, columns=cols))
    print(f"Max Profit for Capacity {capacity}: {max_profit}")


if __name__ == "__main__":
    run("Part A", [4, 6, 8], [7, 6, 9], 14)
    run("Part B", [5, 6, 8], [7, 6, 9], 14)
