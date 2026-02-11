name = input("What's your name? ")
#MATCH

match name:
    case "Harry" | "Hermaione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who? ")
