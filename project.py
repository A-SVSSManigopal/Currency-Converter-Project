#currency converter

def rupees_to_dollars():
    rupees = float(input("Enter the amount in Indian Rupees: "))
    dollar = rupees / 82.74
    return round(dollar, 2)

def dollars_to_rupees():
    dollar = float(input("Enter the amount in Dollars: "))
    rupees = dollar * 82.74
    return round(rupees, 2)


def rupees_to_euros():
    rupees = float(input("Enter the amount in Indian Rupees: "))
    euro = rupees / 89.5
    return round(euro, 2)

def euros_to_rupees():
    euro = float(input("Enter the amount in Euros: "))
    rupees = euro * 89.5
    return round(rupees, 2)


def rupees_to_pounds():
    rupees = float(input("Enter the amount in Indian Rupees: "))
    pound = rupees / 104.2
    return round(pound, 2)

def pounds_to_rupees():
    pound = float(input("Enter the amount in Pounds: "))
    rupees = pound * 104.2
    return round(rupees, 2)


def rupees_to_yen():
    rupees = float(input("Enter the amount in Indian Rupees: "))
    yen = rupees / 0.56
    return round(yen, 2)

def yen_to_rupees():
    yen = float(input("Enter the amount in Yen: "))
    rupees = yen * 0.56
    return round(rupees, 2)


def rupees_to_aud():
    rupees = float(input("Enter the amount in Indian Rupees: "))
    aud = rupees / 54.3
    return round(aud, 2)

def aud_to_rupees():
    aud = float(input("Enter the amount in Australian Dollars: "))
    rupees = aud * 54.3
    return round(rupees, 2)


print("CURRENCY CONVERTER")
print("1. Rupees to Dollars")
print("2. Dollars to Rupees")
print("3. Rupees to Euros")
print("4. Euros to Rupees")
print("5. Rupees to Pounds")
print("6. Pounds to Rupees")
print("7. Rupees to Yen")
print("8. Yen to Rupees")
print("9. Rupees to AUD")
print("10. AUD to Rupees")

option = int(input("Choose an option: "))

if option == 1:
    print(f"The amount in Dollars is: $ {rupees_to_dollars()}")
elif option == 2:
    print(f"The amount in Rupees is: ₹ {dollars_to_rupees()}")
elif option == 3:
    print(f"The amount in Euros is: € {rupees_to_euros()}")
elif option == 4:
    print(f"The amount in Rupees is: ₹ {euros_to_rupees()}")
elif option == 5:
    print(f"The amount in Pounds is: £ {rupees_to_pounds()}")
elif option == 6:
    print(f"The amount in Rupees is: ₹ {pounds_to_rupees()}")
elif option == 7:
    print(f"The amount in Yen is: ¥ {rupees_to_yen()}")
elif option == 8:
    print(f"The amount in Rupees is: ₹ {yen_to_rupees()}")
elif option == 9:
    print(f"The amount in AUD is: A$ {rupees_to_aud()}")
elif option == 10:
    print(f"The amount in Rupees is: ₹ {aud_to_rupees()}")
else:
    print("Invalid Option! Please choose a valid conversion.")
