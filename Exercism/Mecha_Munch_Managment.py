def add_item(current_cart, items_to_add):
    dic = dict(current_cart)
    for current in items_to_add:
        dic[current] = dic.get(current , 0) + 1
    return dic


def read_notes(notes):
    dic = {}
    for note in notes:
        dic[note]=dic.get(note,0) + 1
    return dic

def update_recipes(ideas, recipe_updates):
    ideas.update(recipe_updates)
    return ideas
    
def sort_entries(cart):
    c = dict(sorted(cart.items()))
    return c
    
def send_to_store(cart, aisle_mapping):
    dic = {}
    for item in cart:
        dic[item] = [cart[item]] + aisle_mapping[item]
    n = dict(reversed(sorted(dic.items())))
    return n
    
def update_store_inventory(fulfillment_cart, store_inventory):
    dic = {} 
    for item in store_inventory:
            if item in fulfillment_cart :
                remaning = store_inventory[item][0]- fulfillment_cart[item][0]
                if remaning == 0 :
                    dic[item] = ["Out of Stock"] + store_inventory[item][1:] 
                else:
                    dic[item] = [remaning] + store_inventory[item][1:] 
            else:
                dic[item] = store_inventory[item]
    return dic 