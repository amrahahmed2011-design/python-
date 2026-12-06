import numpy as np
data_type = [('Name', 'S15'), ('class', 'int'), ('Height', 'float')]
students_details = [("JAMES",5,48.5),("JOHN",6,52.5),("JACK",5,49.5),("JILL",6,51.5)]
#CREATE A STRUCTURED ARRAY
students = np.array(students_details,dtype = data_type)
print("ORIGINAL ARRAY")
print(students)
#SORT BY HEIGHT
print("SORT BY HEIGHT")
print(np.sort(students, order='Height'))