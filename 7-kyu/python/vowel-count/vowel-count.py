def get_count(sentence):
    vovels = 0 
    for i in sentence:
        if i.lower() in 'aoiue':
            vovels += 1
    return vovels 
    