
def main():
    time = input("what time is it? ")
    if 7<= convert(time) < 8:
        print("breakfast time")
    elif 12 <= convert(time) <= 13:
        print("lunch time")
    elif 18 <= convert(time) < 19:
        print("dinner time")
    else:
        print("")


def convert(time):
    if "p.m." in time:
        time = time.replace("p.m." , "")
        [hours , minutes ] = time.split(":")
        hours =int(hours)
        if hours != 12:
           hours+=12

        time = float(hours+ (float(minutes)/60) )
        return time

    if  "a.m." in time:
        time = time.replace("a.m." , "")
        [hours , minutes ] = time.split(":")
        hours = int(hours)
        if hours == 12:
            hours = 0
        time = float(hours + (float(minutes)/60) )
        return time
    [hours , minutes] = time.split(":")
    time = float(int(hours) + (float(minutes)/60) )
    return time

if __name__ == "__main__":
    main()
