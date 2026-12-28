def score(x, y):
    
    if 0 <= ((x**2) + (y**2))**.5 <= 1 :
        return 10
    if  1 < ((x**2) + (y**2))**.5 <= 5:
        return 5
    if  5 < ((x**2) + (y**2))**.5 <= 10:
        return 1
        
    return 0

"""
import math

def score(x, y):
    
    if 0 <= math.sqrt((x**2) + (y**2)) <= 1 :
        return 10
    if  1 < math.sqrt((x**2) + (y**2)) <= 5:
        return 5
    if  5 < math.sqrt((x**2) + (y**2)) <= 10:
        return 1
        
    return 0

"""