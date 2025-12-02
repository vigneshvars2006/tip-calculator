print("Welcome to the tip calculator!")
bill_amount = float(input("What was the total bill? $ "))
tip_percentage = int(input("How much tip would you like to give? 10,12, or 15? : "))
num_of_people = int(input("How many people would like to split the bill? :"))

num1 = tip_percentage / 100
num2 = num1 * bill_amount + bill_amount
amount_per_person = num2 / num_of_people
final_amount = round(amount_per_person,2)

print(f"Each person should pay: ${final_amount}")




