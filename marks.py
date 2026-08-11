name = input("Enter student name: ")

maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
english = float(input("Enter English marks: "))

print("\n--- Student Marks ---")
print("Name    :", name)
print("Maths   :", maths)
print("Science :", science)
print("English :", english)

total = maths + science + english
percentage = total / 3

print("Total   :", total)
print("Percentage :", percentage, "%")
