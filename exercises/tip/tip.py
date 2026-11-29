def dollars_to_float(amount):
    new_amount = float(amount.replace("$", ""))
    return new_amount

def percent_to_float(rate):
    real_rate = float(rate.replace("%", ""))
    real_rate = real_rate/100
    return real_rate

amount = dollars_to_float(input("How much is the Meal? "))
tip_percent = percent_to_float(input("What is the rate of the tip? "))
tip = amount * tip_percent
print(f"Tip amount is: ${tip:.2f}")