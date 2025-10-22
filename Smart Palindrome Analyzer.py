# Task 2: Smart Palindrome Analyzer
# Step 1: Take input sentence
sentence = input("Enter a sentence: ")

# Step 2: Remove spaces and special characters, make lowercase
clean_sentence = ""
for ch in sentence:
    if ch.isalnum():  # Keep only letters and numbers
        clean_sentence += ch.lower()

# Step 3: Check if palindrome
if clean_sentence == clean_sentence[::-1]:
    print("✅ It's a palindrome!")
else:
    print("❌ Not a palindrome.")
