# .split() method
# Word Counter
# Write a function count_words(text) that takes a string with messy spacing and returns the total number of words.
class Solution:
    def count_words(self, text):
        text = text.split()
        return len(text)
        
text = Solution()
print(text.count_words("Fly me to the moon"))

