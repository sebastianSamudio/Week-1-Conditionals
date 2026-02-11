def main():
    universe_question = input("What is the Answer to the great Question of life, the universe, and Everything? ")
    if exepcion(universe_question) == "42" or exepcion(universe_question) == "forty-two" or exepcion(universe_question) == "forty two":
        print("Yes")
    else:
        print("No")

def exepcion(n):
    return (n).lower().lstrip().rstrip()

main()