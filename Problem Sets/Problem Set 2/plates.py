def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not 2 <= len(s) <= 6:
        return False
    elif not s[0].isalpha() or not s[1].isalpha():
        return False

    if s.isalpha():
        return True

    if s[2:].isdigit() and s[2] != "0":
        return True

    if s[3:].isdigit() and s[0:3].isalpha() and s[3] != "0":
        return True

    if s[4:].isdigit() and s[0:4].isalpha() and s[4] != "0":
        return True
    if s[5:].isdigit() and s[0:5].isalpha() and s[5] != "0":
        return True

    if s[6:].isdigit() and s[0:6].isalpha() and s[6] != "0":
        return True

main()
