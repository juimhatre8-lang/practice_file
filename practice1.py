name = input("Enter your name: ")
roll_number = input("Enter your roll number: ")

a = int(input("enter marks1: "))
b = int(input("enter marks2: "))
c = int(input("enter marks3: "))

total = a + b + c
average = total / 3

percentage = (total / 300) * 100

print("\nStudent results:")
print("Name:\t", name)
print("Roll Number:\t", roll_number)
print("Total Marks:\t", total)
print("Average Marks:\t", average)
print("Percentage:\t", percentage)