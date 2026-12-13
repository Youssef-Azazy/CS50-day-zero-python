students = [
    {"Name" : "Harry" , "House" : "gryfendor" , "Patronus" : "other" },
    {"Name" : "Hermony" , "House" : "Gryfendor" , "Patronus" : "stag"},
    {"Name" : "Ron" , "House" : "Gryfendor" , "Patronus" : "Jack Russell"},
    {"Name" : "Draco" , "House" : "sylathrin" , "Patronus" : None}
]


def main():
    print_square(50 , 6)

def print_square(weight , height):
    for i in range(height):
        if i == 0 or i == height-1 :
            for j in range(weight):
                print("*" , end = "") 
            print()
        else :
            student = students[i-1]               
            print("*",f"{student['Name']} | {student['House']} | {student['Patronus']}".ljust(46) , "*" ,end="")

            print()

main()