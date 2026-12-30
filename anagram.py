a = input("First word: ").replace(" ", "").lower()
b = input("Second word: ").replace(" ", "").lower()
print("Anagram" if sorted(a) == sorted(b) else "Not Anagram")