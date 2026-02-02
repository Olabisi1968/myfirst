# Create a script that analyzes a block of text
# (e.g., a multi-line string). The script must:

# Iterate through each character of the text.
# Count the number of uppercase letters, 
# lowercase letters, digits, and spaces.
# Use if-elif-else statements to categorize 
# each character.
# After the loop, print a report with 
# the final counts for each category.
def analyse_text(text_block):
    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    space_count = 0
    # Iterate through each character of the text
    for char in text_block:
        # Use if-elif-else statements to categorize each character
        if char.isupper():
            uppercase_count += 1
        elif char.islower():
            lowercase_count += 1
        elif char.isdigit():
            digit_count += 1
        elif char.isspace():
            space_count += 1
            
 
    return uppercase_count, lowercase_count, digit_count, space_count
# sample multi-line string
sample_text = """join
All
vally
Join
Woment
BUGGY
is SDG
Olabisi
ltS
Your
(360)
+"""
# Call the function to get counts
counts = analyse_text(sample_text)
uppercase, lowercase, digits, spaces = counts
# print a report with the final counts for each category.
print("---Character Analysis Report---")
print(f"Uppercase letters: {uppercase}")
print(f"Lowercase letters: {lowercase}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")
print("--------------------")