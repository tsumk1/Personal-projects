# Merge Two Sorted Arrays -- Version2 -- Two pointers
arr1 = [1, 3, 5, 8]
arr2 = [2, 4, 6, 7]
arr3 = []
i = 0 
j = 0 
while i < len(arr1) and j < len(arr2):

    if arr1[i] < arr2[j]:
        arr3.append(arr1[i])
        i += 1 
    else:
        arr3.append(arr2[j])
        j += 1 
    

print(arr3)