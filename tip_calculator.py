
bill = float(input("enter the bill amount: "))
tip_percentage = float(input("enter the tip percentage: "))
tip_amount = (bill * tip_percentage /100 )
print(f"Tip amount: R{tip_amount:.2f}")
total_amount = bill + tip_amount
print(f'total amount: R{total_amount:.2f}') 
people = int(input('how many people are splitting the bill ?'))
split_amount = total_amount / people
print(f'Each person should pay: R{split_amount:.2f}')
#this code calculates the tip amount based on the bill amount and tip percentage, then calculates the total amount including the tip, and finally splits the total amount among a specified number of people.