def main():
    sentence = input("Input: ")
    print("Output: " , end = "")
    remove_vowels(sentence)

def remove_vowels(sentence):
    vowels = ["A" ,"a" ,"O","o" , "U", "u" ,"E","e", "I" ,"i"]
    for i in range(len(sentence)):
        if sentence[i] not in vowels:
            word = print(sentence[i],end="")
main()
