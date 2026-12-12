def get_word():
    c = input("please, enter what you want? ").replace("camel","snake")
    is_upper(c)


def is_upper(c):
    word = []
    for word in c:
        b = word.isupper()
        if b :
            print ("_"+word.lower(), end="")
        else:
            print (word , end="")
get_word()

