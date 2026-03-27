
num = int(input("Enter a number: "))

odd_numbers = [x for x in range(num) if x % 2 != 0]

even_numbers = [x for x in range(num) if x % 2 == 0]

fruits = ["apple", "banana", "cherry", "mango", "orange"]

capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)
print("Original fruits:", fruits)
print("Capitalized fruits:", capitalized_fruits)