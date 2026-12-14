def get_rounds(number):
    num = list(range(number , number + 3))
    return num

def concatenate_rounds(rounds_1, rounds_2):
    total = rounds_1 + rounds_2
    return total

def list_contains_round(rounds, number):
    if number in rounds:
        return True
    else:
        return False

def card_average(hand):
    total = 0
    for i in range(len(hand)):
        total = total+ hand[i]
    return round(float(total/len(hand)),2)

def approx_average_is_average(hand):
    if card_average(hand) == (hand[0]+hand[-1])/2 or card_average(hand) == hand[len(hand)//2] :
        return True
    else:
        return False


def average_even_is_average_odd(hand):
    total = 0
    n =0
    count = 0 
    f =0
    for i in range(len(hand)):
        if i % 2 ==0:
            total = total+ hand[i]
            n += 1
        else:
            f += hand[i]
            count +=1
    if count != 0 and n != 0:
        if f / count == total / n:
            return True
        else: 
            return False 
    else: 
        return False

def maybe_double_last(hand):
    if hand[-1] == 11:
        hand[-1] = hand[-1]*2
        return hand
    else:
        return hand