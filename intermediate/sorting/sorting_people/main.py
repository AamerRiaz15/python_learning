people = [
    ("Aamer", 25, 180),
    ("Bilal", 30, 175),
    ("Charlie", 22, 190),
    ("Dina", 25, 165),
    ("Eli", 30, 180)
]

sorted_age = sorted(people, key=lambda x: x[1])
sorted_height = sorted(people, key=lambda x: x[2], reverse=True)

def advanced_sort(tup1):
    return (tup1[1], tup1[2])

sorted_advanced = sorted(people, key=advanced_sort)
print(sorted_advanced)
