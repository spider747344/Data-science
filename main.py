import numpy as np

data_type = [('name','S15'), ('class', int), ('height', float)]
student_details = [('James', 5,48.5),('Nail', 6, 52.5),('Paul', 5, 42.10), ('pit', 5, 40.11)]

#create a structured array
students = np.array(student_details, dtype=data_type)
print("Original array:")
print(students)
print("Accessing First Element")
print(students[0])
print("Slicing: ")
print(students[0:2])
print("Datatype of Array: ")
print(students.dtype)
print("Shape of Array: ")
print(students.shape)
print("Sort by height")
print(np.sort(students, order='height'))