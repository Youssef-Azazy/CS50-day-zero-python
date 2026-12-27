date = {
    "January" : 1 ,
    "February" : 2 ,
    "March" : 3 ,
    "April" : 4 ,
    "May": 5 ,
    "June": 6 ,
    "July": 7 ,
    "August": 8 ,
    "September": 9 ,
    "October": 10 ,
    "November": 11 ,
    "December" : 12
}

while True:
    try:

        raw = input("Date: ").strip()

        if "/" in raw and not raw[0].isdigit():
            continue

        if "/" in raw:
            f = raw.split("/")
        elif "," in raw:
            f = raw.replace(",", "").split()
        else:
            raise ValueError()

        if len(f) != 3:
            raise ValueError()

        l, n, h = f
        n = int(n)

        if l in date:
            month = date[l]

        else:
            month = int(l)
            if not 0 < month <= 12:
                raise ValueError()

        if not 1 <= n <= 31:
            raise ValueError()

        print(f"{h}-{month:02}-{n:02}")

    except ValueError:
        pass
    else:
        break