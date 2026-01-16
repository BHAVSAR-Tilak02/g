age = 22
is_student = True

name = input(" Enter your name: ")
print("Hello, My name is " + name)

skills = ["python", "GenAI", "API"]

profile = {"name": "Tilak", "Role": "AI Engineer", "skills": skills}

print(profile["name"])

Age = input("Your Age :")

if age > 18:
    print("Eligible")
else:
    print("Not Eligible")
