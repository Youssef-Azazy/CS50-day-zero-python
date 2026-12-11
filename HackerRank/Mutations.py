def mutate_string(string, position, character):
    # character = list(string)
    # character[position] = "k"
    # string = ''.join(character)
    return string[:position] + character + string[ position + 1 :]
    
    return 

if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)