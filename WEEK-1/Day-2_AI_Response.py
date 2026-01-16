def ai_reply(user_input):
    # Create a dictionary to store the AI's response
    response = {"reply": "You asked About:" + user_input, "success": "True"}
    return response  # Return the response dictionary from the function


# Call the function and pass a topic as input
result = ai_reply("Ai engineering")

print(result["reply"])  # Print only the AI reply from the returned dictionary