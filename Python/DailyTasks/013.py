# Find the Majority Element
# Find the element that appears more than half the time.

# Given an array of integers, find the element that appears more than n / 2 times.

# You can assume that such an element always exists.
numbers = [3, 3, 4, 2, 3, 3, 3]
n = len(numbers)
count = {}
for i in numbers:
    if i in count:
        count[i] += 1  
    else:             
        count[i] = 1

for i in count:
    if count[i] > n/2:
        print(i)
        break
else:
    print("Такого нема")