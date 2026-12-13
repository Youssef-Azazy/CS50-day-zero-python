
def add_prefix_un(word):
    return "un"+word
    
def make_word_groups(vocab_words):
    prefix = vocab_words[0]
    result = prefix + " :: "
    for i in range( 1 , len(vocab_words)):       
        result +=  prefix + vocab_words[i]
        if i != len(vocab_words)-1:
            result += " :: "
    return result

def remove_suffix_ness(word):
    if "ness" in word:
        word = word.replace("ness" , "")
        if word.endswith("i"):
            word = word[:-1] + "y"
    return word



def adjective_to_verb(sentence, index):
    sentence = sentence.replace("." , "").split()
    return sentence[index] + "en"

