def xo(s):
    o = 0 
    x = 0
    for c in s.lower(): 
        if c == 'o':
            o += 1
        if c == 'x':
            x += 1 
    if o == x:
        return True
    else:
        return False