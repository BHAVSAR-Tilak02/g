"""
1️⃣ What are Lists? (Simple Meaning)
A list is a collection of multiple values stored in one variable.

Example:

List of skills
List of user messages
List of AI responses
List of documents in RAG systems
"""

#------------------------------------#
# 2️⃣ Creating and Using Lists #

skills = ["Python", "AI", "GenAI"]
print(skills)

# Using Index #
print(skills[2]) # Output: GenAI

#------------------------------------#
# 3️⃣ Looping through a List #

for skill in skills:
    print(skill)
    
#------------------------------------#
# 4️⃣ List Operations #

skills.append("M Learning") # Adding an item
skills.remove("AI") # Removing an item
print(len(skills))  # Length of the list

#------------------------------------#
# 5️⃣ Tuples #

languages = ("PYTHON", "JAVA", "C++")
# A tuple is like a list but cannot be changed. #