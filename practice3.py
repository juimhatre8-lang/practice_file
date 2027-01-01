name = input("Enter your name: ")
hours = int(input("Enter working hours per day:"))
days = int(input("Enter number of working days:"))
payment = int(input("Enter payment per hour:"))

total_hours = hours * days
total_salary =total_hours * payment
average_salary = total_salary / days
tax = total_salary * 5/100
salary_after_tax = total_salary - tax

print("\nemployee details:")
print("Name:\t", name)
print("Total working hours:\t", total_hours)
print("Total salary:\t", total_salary)  
print("Average salary:\t", average_salary)
print("salary after deducting 5% tax:",salary_after_tax)