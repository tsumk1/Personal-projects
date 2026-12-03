# Find the Missing Number
# Find the missing number in an array.
# You are given an array containing distinct numbers from 0 to n, with exactly one number missing. Find the missing number.
num = [3, 0, 1]
num.sort()
for i in range(len(num) - 1): #- O(n) по ідеї. Бо цикл є , і проходиться він по всім елементам n
    if num[i+1] - num[i] == 2:
        print("Missing: ",num[i] + 1)
    