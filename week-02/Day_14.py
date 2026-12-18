def get_coordinate(record):
    treasure, coordinate = record
    return coordinate

def convert_coordinate(coordinate):
   return tuple(coordinate) 

def compare_records(azara_record, rui_record):
    treasure , coordinate = azara_record
    location, c , quadrant = rui_record
    if tuple(coordinate) == c :
        return True
    else:
        return False
        
        
def create_record(azara_record, rui_record):
    treasure, coordinate = azara_record
    location, c, quadrant = rui_record
    if tuple(coordinate) != tuple(c):
        return "not a match"
    return treasure, coordinate , location, c, quadrant
    
def clean_up(combined_record_group):
    cleaned_records = []
    for record in combined_record_group:
        cleaned_record = list(record)
        cleaned_record.pop(1)
        cleaned_records.append(tuple(cleaned_record))
    return "\n".join(str(record) for record in cleaned_records) + "\n"