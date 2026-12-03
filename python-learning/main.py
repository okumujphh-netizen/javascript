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
