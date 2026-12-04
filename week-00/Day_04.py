def main():
    difficulty = input("Difficult or casual? ").strip().lower()

    if not (difficulty == "difficult" or difficulty == "casual"):
        print("enter right difficulty")
        return

    players_numbers = input("singleplayer or multiplayer? ").strip().lower()

    if not (players_numbers == "singleplayer" or players_numbers == "multiplayer"):
        print("enter right players_numbers")
        return

    match difficulty , players_numbers :
        case "difficult" ,"singleplayer" :
             recommend("Crushwords")
        case "difficult" , "multiplayer" :
            recommend("eFootball")

        case "casual" , "singleplayer":
            recommend("Subway Surfers")
        case "casual" , "multiplayer":
             recommend("Army")



    # if players_numbers == "singleplayer" and difficulty == "difficult":
    #    recommend("crushwards")

    # if players_numbers == "multiplayer" and difficulty == "difficult":
    #     recommend("efootball")

    # if players_numbers == "singleplayer" and difficulty == "casual":
    #     recommend("subway")

    # if players_numbers == "multiplayer" and difficulty == "casual":
    #     recommend("army")
    
    
def recommend(game):
    print("you might like" , game)
main()