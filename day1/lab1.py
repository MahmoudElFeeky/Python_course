# Lab 1: task 1
print("Task 1: ")
fname = input("Enter your first name: ")
lname = input("Enter your last name: ")
print(lname + " " + fname)

# Lab 1: task 2
print("Task 2: ")
n = input("Enter an integer: ")
nn = n + n 
nnn = n + n + n 
result = int(n) + int(nn) + int(nnn)
print("Result=", result)

# Lab 1: task 3
print("Task 3: ")
print("""a string that you "don't" have to escape
This
is a ....... multi-line
heredoc string --------> example""")

# Lab 1: task 4
print("Task 4: ")
import math
radius = 6
volume = (4/3) * math.pi * (radius ** 3)
print("The volume of the sphere is:", volume)

# Lab 1: task 5
print("Task 5: ")
base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
area = 0.5 * base * height
print("The area of the triangle is:", area)

# Lab 1: task 6
print("Task 6: ")
for i in range(1, 6):
  for j in range(i):
    print("* ", end="")
  print()

for i in range(4, 0, -1):
  for j in range(i):
    print("* ", end="")
  print()

# Lab 1: task 7
print("Task 7: ")
word = input("Enter a word: ")
reversed = word[::-1]
print("Reversed word:", reversed)

# lab 1: task 8
print("Task 8: ")
for i in range(7):
  if i == 3 or i == 6:
    continue
  print(i, end=" ")
print()

# Lab 1: task 9
print("Task 9: ")
a, b = 0, 1
while b < 50:
  print(b, end=" ")
  a, b = b, a + b
print()

# Lab 1: task 10
print("Task 10: ")
text = input("Enter a string: ")
letters_count = 0
digits_count = 0

for char in text:
  if char.isalpha():
    letters_count += 1
  elif char.isdigit():
    digits_count += 1

print("Letters:", letters_count)
print("Digits:", digits_count)