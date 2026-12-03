# ---Count Local Peaks---
# An element is a peak if it is strictly greater than both its neighbours.
# Count the number of peaks in an array. Ignore the first and last elements.

numbers = [1, 4, 2, 5, 3, 6, 1]
count = 0 

try:
    for j  in range(1, len(numbers)-1): 
        if numbers[j]>numbers[j+1] and numbers[j]>numbers[j-1]:
            count += 1
    print(count)
except Exception:
    print('Error')

# А тут я нарешті зрозуміла те , в чому плуталась весь час.
# А плуталась я в очевидних речах - чому for i in arr - і буде значенням , а варто написати fot i in range(len(arr)-1) - i уже індекс АПДЕЙТ- А -1 ТОГО ШО в останній ітерації і - це останній елемент , кароче нада писать -1 шоб не було проблем
# Це справді ламало мені голову, а щас я поняла. i В МАСИВІ, звісно що дасть значення 
# А і в ДОВЖИНІ МАСИВУ дасть індекси оскільки ДОВЖИНА - це fucking ЧИСЛО. І потім в умові ми підставляємо ці числа , і вже виходять ІНДЕКСИ
# Це було настільки легко. І всьо. Ну капєц 