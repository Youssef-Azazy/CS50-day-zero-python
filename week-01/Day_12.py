def main():
    spacecraft = {"name": "voyager 1"}
    spacecraft.update({"distance" : 163 })
    
    distance = {
        "voyager 1" : 163,
        "voyagar 2" : 85,
        "pioneer 1" : 55,
        "pioneer 2" : 79,
        }
    print(get_information(spacecraft))
    get_distance(distance)
    get_methode(distance)


def get_information(spacecraft):
    return f"""
======Report=====
name: {spacecraft["name"]}
distance: {spacecraft["distance"]} AU
orbit: {spacecraft.get("orbit" , "Unknown")}
=================
"""
def get_distance(distance):
    for name in distance.keys():
        print(f"{name}: {get_values(distance, name)}")


def get_values(distance, name):
    for val in distance.values():
        if val == distance[name]:
            return f"{val} AU"

def get_methode(distance):
    print("Welcome to Spelling Bee!")
    print("Your letters are: v o y a g e r 1 2 p i o n")
    while len(distance) > 0:
        print(f"{len(distance) } words left!")
        guess = input("Guess a word: ")
        if guess == "pioneer 2":
            distance.clear()
            print("you've won")

        if guess in distance.keys():
            piont =distance.pop(guess)
            print(f"Goodjop, The distant is {piont}")
        # print(f"Goodjop, The distant is {distance[guess]}")
        print("that's the game")
main()