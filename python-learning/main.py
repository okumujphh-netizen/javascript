print("Hello, World!")
print("I am learning Python!")

# variable
name = "John"
age = 23
course = "Software Engineering"

print(name)
print(age)
print(course)

# dynamic typing
age = 23
name = "John"
height = 1.75
is_student = True

age = 23
print(type(age))

name = "John"
print(type(name))

company = "Okumu Technologies"
employees = 10
revenue = 500000

name, age, country = "John", 23, "Kenya"

print(name)
print(age)
print(country)

age = 23

print(age == 23)

# naming conventions
first_name = "John"
total_price = 1500
student_age = 23
account_balance = 50000


name = "John"
age = 23
salary = 35000.50
employed = True

print(type(name))
print(type(age))
print(type(salary))
print(type(employed))

# variable reassignement
score = 50

score += 10

# variable usage
student_name = "John"
marks = 85

if marks >= 50:
    print(student_name, "has passed")

else:
    print(student_name, "has failed")


    # DATA STRUCTURES
   #list
students = ["John", "Mary", "Peter", "James"]

print(students[0])
print(students[2])

# changing list
students = ["John", "Mary", "Peter"]

students[1] = "Sarah"

print(students)

# adding items
# use append()
students = ["John", "Mary"]

students.append("Peter")

print(students)

# remove items
# use remove()
students = ["John", "Mary", "Peter"]

students.remove("Mary")

print(students)

#tuples
coordinates = (10, 20)

print(coordinates)

# accessing tuple items
coordinates = (10, 20, 30)

print(coordinates[0])
print(coordinates[1])


# dictionaries
student = {
    "name": "John",
    "age": 23,
    "course": "Software Engineering"
}

print(student["name"])
print(student["age"])

# adding new information
student["country"] = "Kenya"

print(student)

# updating information
student["age"] = 24

print(student)

# removing information


# operators
# arithmetic operators

# addition
a = 10
b = 5

result = a + b

print(result)

# substraction
a = 20
b = 8

result = a - b

print(result)

# multiplication
a = 10
b = 5

result = a * b

print(result)

# division
a = 20
b = 4

result = a / b

print(result)

# floor division
a = 17
b = 5

result = a // b

print(result)

# modulo
a = 17
b = 5

result = a % b

print(result)


# exponentiation
a = 2
b = 3

result = a ** b

print(result)

# comparison operators
# equal to
a = 10
b = 10

print(a == b)

# not equal to
a = 10
b = 5

print(a != b)

# greater than
print(20 > 10)

# less than
age = 18

print(age >= 18)

# assignement operators
# simple operators
balance = 1000

# addition assignement
balance = 1000

balance += 500

print(balance)

# substraction assignement
balance = 1000

balance -= 200

print(balance)

# multplication assignement
price = 100

price *= 3

print(price)

# division assignement
number = 100

number /= 4

print(number)

# modulo assignement
number = 17

number %= 5

print(number)

# exponentiation assignement
number = 2

number **= 3

print(number)

# logical operators
# AND

age = 23
has_id = True

if age >= 18 and has_id:
    print("Access granted")
else:
    print("Access denied")


    # OR

    is_admin = False
is_manager = True

if is_admin or is_manager:
    print("You can access this section")
else:
    print("Access denied")


#NOT
is_blocked = False

if not is_blocked:
    print("Account is active")


    # if statement
    shipment_status = "Delivered"

if shipment_status == "Delivered":
    print("Shipment successfully delivered")

    # elif statement
    marks = 85

if marks >= 90:
    print("Grade A")

elif marks >= 80:
    print("Grade B")

elif marks >= 70:
    print("Grade C")

elif marks >= 60:
    print("Grade D")

else:
    print("Fail")


    # else statement
    balance = 500
withdrawal = 1000

if balance >= withdrawal:
    print("Withdrawal successful")

else:
    print("Insufficient funds")


    #while loop
    number = 1

while number <= 5:
    print(number)
    number += 1

    #intialization
    fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)

    #implicit condition
    number = 1

while number <= 5:
    print(number)
    number += 1

    #looping through a string
    word = "PYTHON"

for letter in word:
    print(letter)

    #looping through a tuple
    cities = ("Nairobi", "Mombasa", "Kisumu")

for city in cities:
    print(city)

    #looping through a dictionary
    cities = ("Nairobi", "Mombasa", "Kisumu")

for city in cities:
    print(city)

    #function
    def calculate_shipping(weight, rate):
    shipping_cost = weight * rate
    return shipping_cost

shipment_1 = calculate_shipping(100, 50)
shipment_2 = calculate_shipping(200, 50)

print(shipment_1)
print(shipment_2)