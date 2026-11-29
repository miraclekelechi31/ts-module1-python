coke_price = 50
amount_paid = 0
while True:
    insert_coin = int(input("Insert a coin($25, $10 or $5): "))
    if insert_coin == 25 or insert_coin == 10 or insert_coin == 5:
        amount_paid += insert_coin
        if amount_paid <= coke_price:
            amount_due = coke_price - amount_paid
            print(f"Amount due: {amount_due}")
        else:
            print("amount complete")
    if amount_paid >= coke_price:
        change_owed = amount_paid - coke_price
        print(f"Change owed: {change_owed}")
        break
   

