def is_palindrome(s):
    s = s.lower().replace(" ", "")  # normalize: ignore case and spaces
    return s == s[::-1]


# Function to create a palindrome
def create_palindrome(s):
    # If already a palindrome, just return it
    if is_palindrome(s):
        return s
    else:
        # Create palindrome by adding reverse (excluding last char)
        palindrome = s + s[-2::-1]
        return palindrome


# --- Main Program ---
print("Palindrome Creator Program")
print("--------------------------")

# Taking user input
text = input("Enter a word: ")

# Generate palindrome
result = create_palindrome(text)

# Display results
print("\nOriginal word:", text)
print("Generated Palindrome:", result)

# Optional check
if is_palindrome(result):
    print("✅ The result is a valid palindrome!")
else:
    print("❌ Something went wrong — not a palindrome.")
