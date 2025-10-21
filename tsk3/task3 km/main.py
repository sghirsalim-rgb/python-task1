# main.py
from my_package import *

# --- Test text function ---
print("Palindrome check:", is_palindrome("level"))
print("Vowel count:", count_vowels("Hello World"))
print("Reversed text:", reverse_text("Python"))
print("Capitalized:", capitalize_words("hello from python"))

# --- Testing file functions ---
filename = "example.txt"

write_file(filename, "Hello this is a test file.\nPython is fun!")
append_to_file(filename, "\nLet's learn more together.")

print("File content:\n", read_file(filename))
print("Word count:", count_words(filename))
print("Search for 'python':", search_in_file(filename, "python"))
print("Lines count:", count_lines(filename))
print("File exists?", file_exists(filename))

delete_file(filename)
print("File exists after deletion?", file_exists(filename))