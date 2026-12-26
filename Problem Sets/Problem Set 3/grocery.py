menu = []

while True:
    try:
        item = input().upper()
        menu.append(item)

    except EOFError:
        break

menu.sort()
Unique_item = list(dict.fromkeys(menu))

for i in range(len(Unique_item)):
    print(menu.count(Unique_item[i]), Unique_item[i])