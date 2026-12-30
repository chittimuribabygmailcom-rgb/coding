text = input("Enter a string: ")
vowels = set("aeiouAEIOU")

count = sum(1 for ch in text if ch in vowels)
print(count)