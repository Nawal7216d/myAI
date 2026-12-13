import json
student_list =[]
for i in range(3):
    name = str(input("Enter your name: "))
    age = int(input("Enter your age: "))
    try :
        cgpa = float(input("Enter your cgpa: "))
    except ValueError :
        print("Invalid cgpa")
        exit()
    finally :
        print("operation completed")
    student_data= {

        "name": name,
        "age": age,
        "cgpa": cgpa
    }
    student_list.append(student_data)

with open("students.json", "w") as file:
    json.dump(student_list,file,indent =4)
with open("students.json", "r") as file:
    student_content = json.load(file)
print(student_content)


