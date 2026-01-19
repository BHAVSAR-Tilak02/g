#(Functions + LOOPS)
students = []

def add_student(name):
    students.append(name)

add_student("Tilak")
add_student("Amit")

for student in students:
    print(student)
    
#------------------------------#
#(Dictionaries + LOOPS)
student = {
    "name": "Tilak",
    "subjects": ["Python", "AI"],
    "passed": True
}

for key, value in student.items():
    print(key, ":", value)

#------------------------------#
#(LOOP + CONDITIONS)
marks = [45, 67, 80, 32]

for mark in marks:
    if mark >= 40:
        print(mark, "Pass")
    else:
        print(mark, "Fail")

#------------------------------#