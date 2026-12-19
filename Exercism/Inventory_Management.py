def create_inventory(items):
    dic = {}
    for item in items:
        dic[item] = dic.get(item, 0) + 1
    return dic
    
def add_items(inventory, items):
    result = dict(inventory)
    for item in items:
        result[item] = result.get(item , 0) + 1
    return result 

def decrement_items(inventory, items):
    result = dict(inventory)
    for item in items:
        if item in inventory:
            result[item] = result.get(item, 0) - 1
            if result[item] < 0:
                result[item] = 0
    return result 



def remove_item(inventory, item):
    if item in inventory :
        inventory.pop(item)
    return inventory
    
def list_inventory(inventory):
    result = []
    for key , val in inventory.items():
        if val != 0:
            result.append((key,val))
    return result