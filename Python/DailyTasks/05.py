#Remove duplicate elements from an array.
#Given an array, create a new array where each number appears only once. Preserve the order of the first occurrence of each element.
numbers = [1, 2, 2, 3, 1, 4, 3]
clear_num = []
seen = set()
for i in numbers:
    if i not in seen:
        seen.add(i) # чому seen? та тому що шукати щось з set набагато швидше ніж зі списку. Пошук в set це - O(n) Ну і бо set працює через хеш-функцію
        clear_num.append(i)

print(clear_num)

# От про які задачі оптимізації говорила Капічина. Нада все таки учить дискретну математику 
      