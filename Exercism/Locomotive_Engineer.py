def get_list_of_wagons(*ID):
    return list(ID)
    
def fix_list_of_wagons(each_wagons_id, missing_wagons):
    list = [each_wagons_id[2]]
    for item in missing_wagons:
        list.append(item)
    for items in each_wagons_id[3:]:
            list.append(items)
    for b in each_wagons_id[:2]:
        list.append(b)
    return list 
    
def add_missing_stops(route , **stop):
    route["stops"] = list(stop.values())
    return route

def extend_route_information(route, more_route_information):
    route.update(more_route_information)
    return route

def fix_wagon_depot(wagons_rows):
    return list(map (list , zip(*wagons_rows)))
