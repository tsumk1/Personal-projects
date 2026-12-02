# Move Zeros to the End
# Move all zeros to the end of the array.
# Given an array, move all zeros to the end while preserving the relative order of the other elements.
num = [0, 1, 0, 3, 12]

num.sort(key=lambda x: x == 0) # лямда отримує елемент x і виводить True якщо воно дорівнює 0. 
#А саме сортування сортує True i False. False == 0 , тому не нульові числа будуть йти першими

print(num)
