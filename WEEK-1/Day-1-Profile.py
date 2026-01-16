name = input("Enter Your name :")
goal = input("Enter your career goal :")

profile = {
    "name": name,
    "goal": goal,
    "Learning_Path" : ["Python", "GenAI", "API's"]
}


print("\n--- AI Career Profile ---")
for key, value in profile.items():
    print(key, ":", value)
