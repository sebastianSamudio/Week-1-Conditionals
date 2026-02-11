def main():
    time_input = input("What time is it? ")
    meal_time = convert(time_input)

    match meal_time:
        case 7.5:
            print("breakfast time")
        case 12.5:
            print("lunch time")
        case 18.5:
            print("dinner time")
        case _:
            print()

def convert(time):
    time = time.lower().strip() 
    hour, minutes =  time.split(":")
    final_time = float(float(hour) + float(minutes)/60)
    if final_time >= 7 and final_time <= 8:
        final_time = 7.5
    elif final_time >= 12 and final_time <= 13:
        final_time = 12.5
    elif final_time >= 18 and final_time <= 19:
        final_time = 18.5
    return(final_time)


if __name__ == "__main__":
    main()
