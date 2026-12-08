# Best Time to Buy and Sell Stock
# Find the maximum possible profit.
# You are given an array where each element represents the price of a stock on a particular day.
# Choose one day to buy and a later day to sell. Find the maximum possible profit.
# If no profit is possible, return 0.
prices = [7, 1, 5, 3, 6, 4]
max_prof = 0 

for i in range(len(prices) - 1):
     for j in range(i+1, len(prices)):
            current = prices[j] - prices[i] 
            if current > max_prof:
                  max_prof = current
print(max_prof)

#--- V2 --- 
min_price = prices[0]
max_prof = 0

for p in prices:
        if p < min_price:
            min_price = p

        prof = p - min_price
        if prof > max_prof:
              max_prof = prof 
print(max_prof)
    