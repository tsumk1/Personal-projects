#First Non-Repeating Number
#Find the first number that appears only once.
#Given an array of integers, find the first element that occurs exactly once.
numbers = [4, 5, 1, 2, 1, 4, 5, 3]
nums2 = {}
for n in numbers:
    if n in nums2:
        nums2[n] += 1  # в першому циклі ми записуємо дані в словник. цифри в списку слугують ключами
    else:              # перше значення кожного ключа в нас 1 , умова питає "Такий ключ є в списку?" -> Якщо є то його значення _++. Якщо ж ключа нема , то створює. Ну логічно 
        nums2[n] = 1
        for i in numbers:
            if nums2[i] == 1: #в другому циклі ми шукаємо ключ зі значенням 1 і обриваємо після цього цикл. Виводимо цей ключ
                break 
print(i)           

# Отож , швидкість такої функції - O(n^2) 