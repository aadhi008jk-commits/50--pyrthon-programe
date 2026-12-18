# P32 - Palindrome text checker
import re

def main():
    phrase = input("Enter a phrase: ")
    normalized = re.sub(r"[^a-z0-9]", "", phrase.lower())
    if not normalized:
        print("Please enter at least one letter or digit.")
    else:
        print("Palindrome" if normalized == normalized[::-1] else "Not a palindrome")

if __name__ == "__main__":
    main()
