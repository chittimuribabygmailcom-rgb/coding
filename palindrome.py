n = int(input("Enter a number: "))
s = str(n)

print("Palindrome" if s == s[::-1] else "Not a palindrome")