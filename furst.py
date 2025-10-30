text = "daiwik"

if len(text) < 2:
    print(f"Oops! The word '{text}' is too short to have a second letter.")
elif text[1] == "h":
    print(f"Yes! The second letter of '{text}' is 'h'.")
else:
    print(f"Nope! The second letter of '{text}' is '{text[1]}', not 'h'.")
