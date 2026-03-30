#Customer system students
students = []   
id_student = int(input(" into id of student: "))
name = input(" into name of student: ")
age = int(input(" into age of student: "))
program = [ "sales" , "aux admin", "assistant accountig" ]
state = ("active" , "desactive")
students = { "name" : name ,
              "age" : age ,
              "program" : program ,
              "state" : state
}



def option():
    while option == 0:

     if option == "1":
        print(students.append(students))

     elif option == "2":
        print(students)

     elif option == 3:
        id_student = name
        print(name)

     elif option == 4:
        print(students.sort(students))

     elif option == 5: 
        print(students.remove(students))

     elif option == 0:
        print("exit")

print("---menu---")
print("1.add student")
print("2.consult students")
print("3.search for id ")
print("4.update info of student")
print("5.delete student")
print("0.exit")