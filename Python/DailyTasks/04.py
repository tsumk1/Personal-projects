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

# #for i in numbers:
#     even += i % 2 == 0 - ще отакий прикольчик, це варіант як можна скоротити 
#     odd += i % 2 != 0



# #for i in numbers:
#     if i % 2 == 0:
#         even += 1 - ну або так , ось цей варіант мені більше подобається
#     else:
#         odd += 1

# А складність алгоритму О(n) тому що проходиться по кожному елементу