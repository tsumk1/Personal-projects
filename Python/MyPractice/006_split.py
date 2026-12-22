# .split() method
# Word Counter
# Write a function count_words(text) that takes a string with messy spacing and returns the total number of words.
class Solution:
    def count_words(self, text):
        text = text.split()
        return len(text)
        
text = Solution()
print(text.count_words("Fly me to the moon"))

# Initials Extractor
# Write a function get_initials(full_name) that takes a person's full name and returns their uppercase initials separated by dots.

class Solution1:
    def get_initials(self, full_name):
        full_name  = full_name.split()
        initials = []
        for word in full_name: 
            initials.append(word[0].upper())
        return ".".join(initials) # точкою зʼєднуємо всі елементи в списку ....(список)
        
full_name = Solution1()
print(full_name.get_initials("george russel"))


# Parse a CSV Row
# Write a function parse_row(row) that takes a single comma-separated string representing a race result, splits it by ,, 
# and returns a dictionary (or just prints the values cleanly) with driver, team, and points.

class Solution2:
    def parse_row(self, row):
        
        row = row.split(",")
        result = {
        "driver": row[0],
        "team": row[1],
        "points": int(row[2])
        }
        return result
    
result1 = Solution2()
print(result1.parse_row("Oscar Piastry, McLaren, 81") )
        




# Extract the Domain from a URL
# Write a function get_domain(url) that strips away the protocol (https://) and any trailing path to return just the domain name.


class Solution3:
    def get_domain(self, url):
        url = url.split("/")
        for i in range(len(url)):
            if url[i-1] == "":
                return url[i]
            
result2 = Solution3()
print(result2.get_domain("https://site.com/profile/settings"))


# Reverse the Word Order
# Write a function reverse_words(sentence) that reverses the order of words in a sentence 
# (not the letters inside the words) and removes extra spaces.

class Solution4:
    def reverse_words(self, sentence):
        words = sentence.split()
        words.reverse()
        return " ".join(words)
    
result3 = Solution4()
print(result3.reverse_words("Hello from Kyiv"))        
