# Merge Two Sorted Arrays
# Merge two sorted arrays into one sorted array.
# Given two arrays sorted in ascending order, merge them into a single sorted array.
# Do not use sort() or sorted().
arr1 = [1, 3, 5, 8]
arr2 = [2, 4, 6, 7]
arr3 = arr1+arr2

for i in range(len(arr3) - 1):
     for j in range(i+1, len(arr3)):
          if arr3[i] > arr3[j]:
             arr3[i], arr3[j] = arr3[j], arr3[i]
     
print(arr3)