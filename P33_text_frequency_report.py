# P33 - Text frequency report
from collections import Counter

def main():
    sentence = input("Enter a sentence: ")
    vowels = sum(1 for char in sentence.lower() if char in "aeiou")
    words = sentence.split()
    frequencies = Counter(sentence)
    print("Vowel count:", vowels)
    print("Word count:", len(words))
    print("Character frequencies (including spaces):")
    for char, count in sorted(frequencies.items()):
        label = "<space>" if char == " " else repr(char)
        print(f"{label}: {count}")

if __name__ == "__main__":
    main()
