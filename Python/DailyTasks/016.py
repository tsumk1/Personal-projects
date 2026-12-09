# Find the First Duplicate
# Given an array of integers, find the first number that appears more than once. Return None if there are no duplicates.
numbers = [2, 1, 3, 5, 3, 2]

nada_spisok = []
for i in numbers:
    if i not in nada_spisok: 
        nada_spisok.append(i)
        
    else:
        print(i)
        break

#THE WORST CASE cause it`s O(n^2), but it`s my solution ..., BUT if we change it on SET

numbers = [2, 1, 3, 5, 3, 2]

nada_spisok = set()
for i in numbers:
    if i not in nada_spisok: 
        nada_spisok.add(i)
        
    else:
        print(i)
        break