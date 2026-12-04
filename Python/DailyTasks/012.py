# Maximum Consecutive Ones
# Find the longest sequence of consecutive ones.
# Given a binary array containing only 0 and 1, find the maximum number of consecutive 1s.
numbers = [1, 1, 1, 1, 0, 1, 1, 1]
current =  0
best = 0
for i in numbers: 
    if i == 1: 
        current += 1
    else:
        current = 0 
    if current > best:
        best = current
print(best)