while True:
    try:
        numerator = int(input("Enter the numerator: "))
        denominator = int(input("Enter the denominator: "))
        if numerator < 0 or denominator < 0:
            print("Enter a Valid Number")
            continue
        elif numerator <= denominator:

            fraction = numerator/denominator
            percentage = fraction * 100
        elif numerator > denominator:
            print("Numerator should be less than the denominator")
            continue
        break
    except ZeroDivisionError:
        print("Enter denominator greater than Zero")
        continue
    except ValueError:
        print("Enter an Integer")


if percentage <= 1:
    print("E (Empty)")
elif percentage >= 99:
    print("F (Full)")
else:
    print(f"{percentage:.0f}%")
