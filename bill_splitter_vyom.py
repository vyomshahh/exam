print("------------|Welcome to Bill Splitter|------------")
print('''
''')
bill=float(input("Enter the total bill amount: $"))
number_of_people=int(input("Enter the number of people:"))
if number_of_people<=0:
    print("Number of people should be greater than 0. Please enter a valid number.")
    number_of_people=int(input("Enter the number of people:"))
tip=float(input("Enter the tip percentage you want to give(0,5,10,15,20): "))
print('''
''')
tip_amount=bill*tip/100
total_bill=bill+tip_amount
each_person_should_pay=total_bill/number_of_people
print("Tip amount: $",tip_amount)
print("Total bill amount: $",total_bill)
print("Each person should pay: $",each_person_should_pay)
print('''
''')
ask=input("Would you like to split another bill? (yes/no): ")
while True:
    if ask=="yes" or ask=="Yes" or ask=="YES" or ask=="y" or ask=="Y" or ask=="yEs" or ask=="YeS" or ask=="YEs" or ask=="yeS":
        bill=float(input("Enter the total bill amount: $"))
        number_of_people=int(input("Enter the number of people: "))
        tip=float(input("Enter the tip percentage you want to give(0,5,10,15,20): "))
        print('''
        ''')
        tip_amount=bill*tip/100
        total_bill=bill+tip_amount
        each_person_should_pay=total_bill/number_of_people
        print("Tip amount: $", tip_amount)
        print("Total bill amount: $", total_bill)
        print("Each person should pay: $", each_person_should_pay)
    elif ask=="no" or ask=="No" or ask=="NO" or ask=="n" or ask=="N" or ask=="nO":
        print('''
    ''')
        print("Thank you for using Bill Splitter.Have a great day!")
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")


    
    
    
    