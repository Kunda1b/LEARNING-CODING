names = []
ages = []

while True:
    name = input("Enter name: ")
    age = int(input("Enter age: "))

    if age < 0:
        print("Invalid age, try again.")
        continue

    names.append(name)
    ages.append(age)

    if age < 13:
        print("Hi", name + ", You are a child. Next year you will be", age + 1)
    elif age <= 19:
        print("Hi", name + ", You are a teenager. Next year you will be", age + 1)
    else:
        print("Hi", name + ", You are an adult. Next year you will be", age + 1)

    again = input("Do you want to add another person? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break

# Print summary
print("\nSummary of all entries:")
for i in range(len(names)):
    print(names[i], "-", ages[i], "years old")

