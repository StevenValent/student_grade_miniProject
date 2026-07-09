# Student Grade Mini Project
print("========= STUDENT GRADE =========")
students = []

def greet():
    user_name = input("What's your name?: ") 
    print(f"Hello {user_name}!!")
    return(greet)
    
def show_menu():
    print("1. Add Student")
    print("2. View Students")
    print("3. Find Student")
    print("4. Remove Student")
    print("5. Exit")
    return(show_menu)

def choose():
    user_choose = (input("Please choose number menu: "))
    if user_choose == "1":
        student_name_add = (input("Please enter student name: "))
        student_score = int(input("Please enter the student score: "))
        print(f"{student_name_add} - score: {student_score} has been added! to View Student")
        student = {
            "name" : student_name_add,
            "score" : student_score
        }
        students.append(student)
        return(choose)
     
    elif user_choose == "2":
        for  number, name in enumerate(students, start=1):
            print(f"== {number}. {name} ==")
        if (len(students)) == 0:
            print("You don't have Student name")
        return(choose)     
    
    elif user_choose == "3":
        for student in students:
         student_name_find = input("Please enter student name: ")
         student_find = student_name_find.lower()
         if student_find == student["name"].lower():
            print(f"{student["name"]} Score: {student["score"]}")
        return(choose)


    elif user_choose == "4":
        student_name_remove = input("Please enter name student you want remove: ").lower()
        for student in students:  
            if student_name_remove in student["name"].lower():        
                students.remove(student)
                print(f"{student["name"]} has been removed from list")                 
                
    else:
        print("HAVE A GREAT DAY!")
        quit()
greet()

while True:    
    show_menu()
    choose()