import numpy as np 
import pandas as pd 

data = pd.read_csv("students.csv", delimiter=",")

print(data)

#make a search by unique student id function
def search_by_student_id(student_id):
    student_id = str(student_id) #make student id into a string (i.e. S001)

    result = data[data["student_id"] == student_id]

    #in case no student id is found
    if result.empty:
        print("Student_ID doesn't exist.")
    else:
        print(result.to_string(index=False))

#test search by student id
search_by_student_id("S001")

#make a function to search by sleep hours a student gets
def search_by_sleep_hours(sleep_hours):
    sleep_hours = float(sleep_hours)

    result = data[data["sleep_hours"].round(2) == round(sleep_hours, 2)]

    if result.empty:
        print("No students found that slept that amount of hours.")
    else:
        print(f"Students who slept about {sleep_hours} hours.")
        print(result.to_string(index=False))