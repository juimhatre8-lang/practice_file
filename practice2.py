birth = int(input("Enter your birth year: "))
current_year = int(input("Enter the current year: "))

age = current_year - birth
future_age = age + 5
past_age = age - 10
months = age * 12

print("Age calculated")
print("Current Age:", age)
print("Age after 5 years:", future_age)
print("Age 10 years ago:", past_age)
print("Person lived:", months, "months")