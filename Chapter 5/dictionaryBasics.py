# Dictionary Basics 

student= {
    "name": "Mir hunza",
    "city": "Karachi",
    "age": 25,
    "rollNumber": 23,
}

print(type(student))
print(student["name"])
print(student)
print(student["city"])
# student["city"]= "Karachi"
# print(student)
student["favSubject"]= "Maths"
print(student)
student.pop("favSubject")
print(student)
print(student.items())