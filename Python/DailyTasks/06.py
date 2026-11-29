#Find the second-largest unique number.
#Given an array of numbers, find the second-largest number, ignoring duplicates.
numbers = [5, 8, 2, 8, 6, 3]
first_l = max(numbers)
second_l = 0 

for num in numbers[1:]: 
        if num != first_l and num > second_l:
            second_l = num
print(second_l)
print(first_l)
    
