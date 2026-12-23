from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)


def clean_ingredients(dish_name, dish_ingredients):
    c = [dish_name]
    b = []
    for item in dish_ingredients:
        b.append(item)
    c.append(set(b))
    return tuple(c)
    
def check_drinks(drink_name, drink_ingredientsset):

    ingredients = set(drink_ingredientsset)
    if ingredients.isdisjoint(ALCOHOLS) :
        return  drink_name + " Mocktail"
    else:
        return  drink_name + " Cocktail"




def categorize_dish(dish_name, dish_ingredients):
    ingredients = set(dish_ingredients)
    if ingredients.issubset(VEGAN):
        return f"{dish_name}: VEGAN"
    if ingredients.issubset(VEGETARIAN):
        return f"{dish_name}: VEGETARIAN"
    if ingredients.issubset(PALEO):
        return f"{dish_name}: PALEO" 
    if ingredients.issubset(KETO):
        return f"{dish_name}: KETO"
    if ingredients.issubset(OMNIVORE):
        return f"{dish_name}: OMNIVORE"



def tag_special_ingredients(dish):
    dish_name, ingredients = dish
    return dish_name, set(ingredients).intersection(SPECIAL_INGREDIENTS)

def compile_ingredients(dishes):
    ingredients = set()
    for dish in dishes:
        ingredients.update(dish)
    return ingredients

def separate_appetizers(dishes, appetizers):
    dif = set(dishes) - set(appetizers)
    return list(dif)


def singleton_ingredients(dishes, intersection):
    b = set()
    for dish in dishes:
        b.update(dish)
    c = b.difference(intersection)
    return c