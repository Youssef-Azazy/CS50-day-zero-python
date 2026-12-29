import string
def is_pangram(sentence):
    letters = set(sentence.lower())
    return letters.issuperset(set(string.ascii_lowercase))

"""
def is_pangram(sentence):

    letters = set(sentence.lower())
    return all(letter in letters for letter in string.ascii_lowercase)
    """

# def is_pangram(sentence):
#     i = 0
#     d = set (string.ascii_lowercase)
    
#     for lower in d :
#         if lower in sentence.lower()  :
#             i += 1

#     if i == 26 :
#         return True
    
#     return False  
