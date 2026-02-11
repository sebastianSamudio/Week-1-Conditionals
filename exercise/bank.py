def main():
    gretting = input("Gretting: ")
    if exeption(gretting).startswith("hello"):
        print("$0")
    elif exeption(gretting).startswith("h"):
        print("$20")
    else:
        print("$100")

def exeption(n):
    return (n).lower().lstrip().rstrip()

main()
