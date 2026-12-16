def get_grade(s1, s2, s3):
    result = (s1+ s2+ s3)/3
    if result <= 100 and result >= 90 :
        return "A"
    if result < 90 and result >= 80 :
        return "B"
    if result < 80 and result >= 70 :
        return "C"
    if result < 70 and result >= 60 :
        return "D"
    if result < 60 and result >= 0 :
        return "F"
    
    