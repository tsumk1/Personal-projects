# Two Sum опа , таке на літкоді було, чат гпт маладец
# Find two numbers that add up to a target.
# Given an array of integers and a target value, find the indices of two numbers whose sum equals the target.
# You cannot use the same element twice.
num = [2, 7, 11, 15]
target = 9
for i in range(len(num) - 1):
     for j in range(i+1, len(num)):
            if num[i] + num[j] == target:
                print(i, j)
