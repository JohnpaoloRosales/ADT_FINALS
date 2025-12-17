name = input("Full Name: ")
address = input("Address: ")
age = input("Age: ")

print("1. BSIT")
print("2. BSCS")
print("3. BSCPE")

choice = input("Select course: ")

course = "BSIT" if choice=="1" else "BSCS" if choice=="2" else "BSCPE"

subjects = int(input("Number of Subjects: "))
rate = 2000
total = subjects * rate

print("\n--- ENROLLMENT SUMMARY ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("course:", course)
print("Subjects:", subjects)
print("Total Payment:", total)
