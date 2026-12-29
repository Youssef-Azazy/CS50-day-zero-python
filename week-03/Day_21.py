import random
import statistics
import sys

dic = {}

while len(dic) < 10:
    choice = random.choice(["heads", "tails"])
    number = random.randint(1, 10)
    
    if number not in dic:
        dic.update({number:choice})

print(dic)
print(statistics.mean([10 ,100]))
print(sys.argv)

"""
l = {}
cards =[1 ,2 ,3 ,4 ,5,6,7,8,9,10]
random.shuffle(cards)
for card in cards:
    choice = random.choice(["heads", "tails"])
    l[card] = choice
print(l)
"""