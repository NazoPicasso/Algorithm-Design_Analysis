import pandas as pd

# Define item weights, item profits, and knapsack's capacity
# Part A 
item_weights = [4, 6, 8]
item_profits = [7, 6, 9]

# Part B
item_weights = [5, 6, 8]
item_profits = [7, 6, 9]
max_capacity = 14  # Capacity of the knapsack

# Define the dynamic programming function for solving the unbounded knapsack problem
def unbounded_knapsack(max_capacity, item_weights, item_profits, item_count):
    # Create a 2D list to store the maximum profit values
    dp_table = [[0 for _ in range(max_capacity + 1)] for _ in range(item_count + 1)]
    
    # Loop through each item and each capacity
    for item in range(1, item_count + 1): 
        for capacity in range(1, max_capacity + 1): 
            if item_weights[item - 1] <= capacity: 
                # Choose the maximum of excluding or including the current item (unbounded)
                dp_table[item][capacity] = max(dp_table[item - 1][capacity], 
                                               dp_table[item][capacity - item_weights[item - 1]] + item_profits[item - 1])
            else:
                # If the item is too heavy, exclude it and take the value from the previous row
                dp_table[item][capacity] = dp_table[item - 1][capacity]
    return dp_table[item_count][max_capacity], dp_table

# Execute the function with the given weights, profits, and capacity
max_profit, result_table = unbounded_knapsack(max_capacity, item_weights, item_profits, len(item_weights))

# Convert the result table into a DataFrame for better readability, with proper labels
item_labels = ['No Item'] + [f'Item {i} (W={item_weights[i - 1]}, P={item_profits[i - 1]})' for i in range(1, len(item_weights) + 1)]
capacity_labels = [f'C={i}' for i in range(max_capacity + 1)]

# Create the DataFrame with labels
result_df = pd.DataFrame(result_table, index=item_labels, columns=capacity_labels)

# Display the DataFrame
print("\n### Dynamic Programming Table ###")
print(result_df)

# Print the maximum profit value
print("\n### Maximum Profit ###")
print(f"Max Profit for Capacity {max_capacity}: {max_profit}")



