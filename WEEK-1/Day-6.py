#1️⃣ Dictionary#
student = {
    "name" : "Tilak",
    "roll" : 69,
    "course" : "AI Engineering"
}


#------------------------------------#
# 2️⃣ Accessing Dictionary Data #

print(student["grade"])

for key, value in student.items():
    print(key, ":", value)
    
#------------------------------------#
# 3️⃣ Updating Dictionary Values #
    
student["course"] = "AI"
student["grade"] = "A++"

for key, value in student.items():
    print(key, ":", value)
    
#------------------------------------#
# 4️⃣ What is a Set? #
    
skills = {"python", "AI", "python"}
print(skills)