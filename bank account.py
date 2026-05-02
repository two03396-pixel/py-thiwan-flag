
balance = 1000
pin = "1234"

user_pin = input("Enter your PIN: ")

if user_pin == pin:
    withdraw = int(input("How much do you want to withdraw? "))

    if withdraw <= balance:
        balance -= withdraw
        print("Withdrawal successful")
        print("Your remaining balance is:", balance)
    else:
        print("Insufficient balance")
else:
    print("Wrong PIN")



score = input("Enter student's score: ")

if score == "pass":
    ask = int(input("how much sccore did you got"))
    if ask >= 90:
        print("Pass with Distinction.")
    else:
        print("Pass.")
else:
   
    if 45 <= score <= 49:
        print("Fail - Eligible for Retest.")
    else:
        print("Fail.")
