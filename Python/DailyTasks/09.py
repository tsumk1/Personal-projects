# Check Anagrams
# Determine whether two strings are anagrams.
# Two strings are anagrams if they contain exactly the same characters with the same frequencies, but possibly in a different order.
word1 = "listen"
word2 = "silent"

word1_1 = {}
word2_2 = {}
for c in word1:
    if c in word1_1:
        word1_1[c] += 1  
    else:              
        word1_1[c] = 1

for c in word2:
    if c in word2_2:
        word2_2[c] += 1  
    else:              
        word2_2[c] = 1
    
if word1_1 == word2_2: #Оператор == повертає True, якщо в обох словниках однаковий набір ключів і для кожного ключа збігаються значення.
    print(True)
else:
    print(False)