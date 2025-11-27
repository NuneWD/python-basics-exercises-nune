# DAY 1 – Variables & Printing

# TASK 1 – VARIABLE 1
# Create variables: name, age, is_student. Print them.
name = "Nune"
age = 39
is_student = False
print(name, age, is_student)

# TASK 2 – VARIABLE 2
# Create variables: country, population, is_eu_member. Print a sentence using them.
country = "Italy"
population = 50000000
is_eu_member = True
print(f"{country} has population {population} and EU member: {is_eu_member}.")

# TASK 3 – VARIABLE 3
# Create two numbers and print their sum, difference, product, and quotient.
a = 15
b = 5
print("sum:", a + b)
print("difference:", a - b)
print("product:", a * b)
print("quotient:", a / b)


# DAY 2 – More Variables Practice

# TASK 4 – VARIABLE 4
# Create first_name and last_name. Print full_name.
first_name = "Nune"
last_name = "Harutyunyan"
full_name = first_name + " " + last_name
print("Full name:", full_name)

# TASK 5 – VARIABLE 5
# Create: product_price and product_quantity. Calculate total cost.
product_price = 25
product_quantity = 3
total_cost = product_price * product_quantity
print("Total cost:", total_cost)

# TASK 6 – VARIABLE 6
# Create radius and calculate the area of a circle.
import math
radius = 4
area = math.pi * radius ** 2
print("Area:", area)

# TASK 7 – VARIABLE 7
# Create: birth_year, current_year. Calculate age.
birth_year = 1986
current_year = 2025
calculated_age = current_year - birth_year
print("Age:", calculated_age)

# TASK 8 – VARIABLE 8
# Convert temperature from Celsius to Fahrenheit.
celsius = 25
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C = {fahrenheit}°F")

# TASK 9 – VARIABLE 9
# Convert kilometers to meters.
km = 5
meters = km * 1000
print(f"{km} km = {meters} meters")

# TASK 10 – VARIABLE 10
# Calculate yearly salary from monthly salary.
monthly_salary = 1700
yearly_salary = monthly_salary * 12
print("Yearly salary:", yearly_salary)


# DAY 3 – Methods & String Manipulation

# TASK 11 – METHODS 1
# Create a method that returns the square of a number.
def square(n):
    return n * n
print("square(5) =", square(5))

# TASK 12 – METHODS 2
# Create a method that prints a formatted “name + age” sentence.
def print_name_age (name, age):
     print(f"{name} is {age} years old.")
print_name_age("Nune", 39)

# TASK 13 – METHODS 3
# Write a method that multiplies two numbers.
def multiply(x, y):
    return x * y
print("multiply(4,6) =", multiply(4, 6))

# TASK 14 – METHODS 4
# Write a method that checks if a number is even or odd.
def is_even(n):
    return n % 2 == 0
n = 7
print(n, "is even?", is_even(n))

# TASK 15 – METHODS 5
# Write a method that returns the largest of 3 numbers.
def max_of_three(a, b, c):
    return max(a, b, c)
print("max_of_three(3, 9, 5) =", max_of_three(3, 9, 5))

# TASK 16 – STRING MANIPULATION
# Work with: " Python programming is awesome! "
# - strip spaces - length - uppercase - replace “awesome” with “powerful”
s = "  Python programming is awesome!  "
print("original:", repr(s))
print("stripped:", repr(s.strip()))         
print("length:", len(s))                           
print("uppercase:", s.upper())
print("replace:", s.replace("awesome", "powerful"))

# TASK 17 – ADVANCED STRING MANIPULATION
# Given an email string:
# - extract username (before @) - extract domain - print formatted result
email = "nun.harutyunyan@gmail.com"
username = email.split("@")[0]  
domain = email.split("@")[1]
print(f"Email: {email}")
print(f"Username: {username}")
print(f"Domain: {domain}")


# DAY 4 – Math Operators

# TASK 18
# Create x and y. Print +, -, *, /, % results.
x = 10
y = 5
print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)
print("x % y =", x % y)

# TASK 19
# Use a counter variable. Increment 3 times, decrement 2 times, print result.
counter = 5
counter += 1
counter += 1
counter += 1
counter -= 1
counter -= 1
print("counter =", counter)

# TASK 20 – FREE EXERCISE
# Create a mini program combining:
# variables, methods, string manipulation, math operators.
def total_with_discount(price, qty, discount_percent):
    subtotal = price * qty
    discount = subtotal * (discount_percent / 100)
    total = subtotal - discount
    return total
p = 20
q = 4
d = 10   
print(f"Total to pay for {q} items at {p} each with {d}% discount is: {total_with_discount(p,q,d)}")


