# Chapter 14 - Dictionaries (14.6): key/value pairs

students = {"111-34-3434": "John", "132-56-6290": "Peter"}
students["234-56-9010"] = "Susan"          # add
students["111-34-3434"] = "John Smith"     # modify
print(students["234-56-9010"])
print(len(students), "111-34-3434" in students)

for key in students:
    print(key + ":" + students[key])

print(tuple(students.keys()))
print(tuple(students.values()))
print(tuple(students.items()))
print(students.get("999-34-3434"))         # None, no error
print(students.pop("234-56-9010"))         # remove and return
del students["132-56-6290"]
print(students)
students.clear()
print(students, len(students))
