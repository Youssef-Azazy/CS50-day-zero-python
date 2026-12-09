
def value_of_card(card):
    if card == "A" :
        return 1
    elif card == "J" or card == "Q" or card == "K":
        return(10)
    else:
        return(int(card))
           
def higher_card(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)

    if value_one > value_two:
        return card_one
    elif value_two > value_one:
        return card_two
    else:
        return card_one, card_two
    

def value_of_ace(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    if card_one == "A" or card_two == "A":
        return 1
    elif value_one + value_two + 11 > 21 :
        return 1
    else:
        return 11

def is_blackjack(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    condition_one = card_one == "A" and value_two == 10      
    condition_two = card_two == "A" and value_one == 10
    if condition_one or condition_two:
        return True
    else :
        return False

def can_split_pairs(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two) 
    if value_one == value_two  :
        return True
    else :
        return False


def can_double_down(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two) 

    if 9 <= value_one + value_two <= 11 :
        return True
    else :
        return False
    
