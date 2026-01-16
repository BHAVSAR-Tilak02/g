def greet(name):
    print("Hello "+name+"!!!")

greet("Alice")
greet("Johnny")

#------------------------------------#

def add(a, b):
    return a+b
result = add(5, 10)

print(result)

#------------------------------------#

response = {
    "status": "success",
    "output": "Hello ! How can i help U"
}

print(response["status"])
