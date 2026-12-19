def remove_exclamation_marks(s):
    mark = "!"
    return s.translate(str.maketrans("", "", mark))