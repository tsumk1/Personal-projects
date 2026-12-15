def disemvowel(string_):
    vowels = "aeiouAEIOU"
    return string_.translate(str.maketrans("", "", vowels))