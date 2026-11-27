import json

data = '''
{
    "students": [
        {"name": "Ali", "age": 20, "grade": 85},
        {"name": "Sara", "age": 22, "grade": 92},
        {"name": "John", "age": 19, "grade": 78}
    ]
}
'''

dict1 = json.loads(data)

print(dict1)
print("-----")

#for student in dict1["students"]:
    #print(student["name"], "is", student["age"], "and scored", str(student["grade"]) + ".") # Another way

for student in dict1:
    print("Key:", student)
    for i in dict1[student]:
        print(i["name"], "is", i["age"], "and scored", str(i["grade"]) + ".")
