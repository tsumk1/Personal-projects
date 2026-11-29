#Count the even and odd numbers in an array.
numbers = [2, 6, 4, 9, 6, 1]
odd = 0
even = 0 
for i in numbers:
    if i%2 == 0:
        even += 1
    else:
        odd += 1
print('Even:', even,'\n', 'Odd:', odd)