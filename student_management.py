print("  STUDENT MANAGEMENT SYSTEM  ")
students=[]
while True:
    print("\n1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice=int(input("Enter you choice: "))
    if choice==1:
        name=input("Enter your name: ")
        roll_number=int(input("Enter you roll number: "))
        course=input("Enter your course: ")

        students.append({
            "name":name,
            "roll_number":roll_number,
            "course":course
        })
        print("student added successfully ")

    elif choice==2:
        if len(students)==0:
            print("No students found")
        else:
            for student in students:
                print("Name:",student["name"])
                print("Roll Number",student["roll_number"])
                print("Course",student["course"])
                print("--------------------")    
    elif choice==3:
        search=input("Enter student name and Roll number to search: ")
        found =False
        for s in students:
            if s["name"].lower()==search.lower() or str(s["roll_number"])==search:
                print("Student Found")
                print("Name:",s["name"])
                print("Roll number:", s["roll_number"])
                print("Course:", s["course"])
                found=True
        if not found:
            print("student not found")        
    elif choice==4:
        roll_number=int(input("Enter roll number to delete: "))
        found=False
        for s in students:
            if s["roll_number"]==roll_number:
                students.remove(s)
                print("Student deleted successfully")
                found=True
                break
        if not found:
            print("student not found")    
    elif choice==5:
        print("Exit")
        break
    else:
        print("Invalid choice")    


    