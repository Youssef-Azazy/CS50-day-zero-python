fruits = {
    "apple": 130 ,
    "avocado": 50,
    "sweet cherries": 100,
    "banana": 110,
    "cantaloupe":50,
    "grapefruit":60,
    "grapes": 90,
    "honeydew melon":50,
    "kiwifruit":90,
    "traceback":100,
    "pear":100,
}
items = input("Item: ").lower()
if items in fruits:
    print("Calories:",fruits[items])