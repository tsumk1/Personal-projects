def square_digits(num):
    sqr_digits = []
    for i in str(num):
        i = int(i)
        n = i*i
        sqr_digits.append(str(n))   
    return int("".join(sqr_digits))
        
    
    