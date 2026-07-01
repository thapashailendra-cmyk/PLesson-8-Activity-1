classmates = ["Aarav", "Priya", "Rahul", "Sneha", "Dev"]
print("Class list:", classmates)
# Step 2
print("Total students:", len(classmates))
print("First student:", classmates[0])
print("Last student:", classmates[-1])
print("First three:", classmates[:3])
# Step 3
classmates.append("Meera")
print("\nAfter adding Meera:", classmates)
classmates.remove("Dev")
print("After removing Dev:", classmates)
classmates.sort()
print("Sorted alphabetically:", classmates)
classmates.reverse()
print("Reversed:", classmates)
# Step 4
teacher = {"name": "Mr. Sharma", "subject": "Python", "experience": 5}
print("\nTeacher profile:", teacher)
# Step 5
print("Subject:", teacher["subject"])
print("Experience:", teacher.get("experience", "Not found"))
teacher["experience"] = 6
teacher["email"] = "sharma@school.com"
teacher.pop("experience")
print("Updated teacher profile:", teacher)
# Step 6
roll_numbers = [1, 2, 3, 4, 5]
names = ["Aarav", "Priya", "Rahul", "Sneha", "Meera"]
student_directory = dict(zip(roll_numbers, names))