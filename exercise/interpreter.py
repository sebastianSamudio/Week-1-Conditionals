def main():
    expression = input("Expression: ")
    x, y, z = expression.split()
    
    x = float(x)
    z = float(z)



    match y:
        case "+":
            result = x + z
            print(f"{result: .1f}")
        case "-":
            result = x - z
            print(f"{result: .1f}")
        case "*" | "x":
            result = x * z
            print(f"{result: .1f}")
        case "/":
            if z >= 1:
                result = x / z
                print(f"{result: .1f}")
            else: 
                print("Error")
        case _:
            print("Error")

main()

