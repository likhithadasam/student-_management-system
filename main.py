students=[]
search=0
choice=int(input("enter 1 to add 2 to display 3 to search 4 to update 5 to find total number of students 6 to exit 7 to delete a student"))
while(choice!=6):
    if choice==1:
        if len(students)>1:
            while True:
                id=int(input("enter student id"))
                found=0
                for i in range(len(students)):
                   if students[i]["student_id"]==id:
                        found=1
                        print("student id already exists")
                        break
                if found==0:
                    import student
                    students.append(student.add())
                    break
        else:
            import student
            students.append(student.add())
        print("student is successfully added!")
    elif choice==2:
        for i in range(len(students)):
            print("Name    : ",students[i]["name"])
            print("Id      : ",students[i]["student_id"])
            print("Branch  : ",students[i]["branch"])
            print("Section : ",students[i]["section"])
            print("Year    : ",students[i]["year"])
            print("----------")
    elif choice==3:
        search=int(input("Enter student id : "))
        found=False
        for i in range(len(students)):
            if students[i]["student_id"]==search:
                print("student found")
                print("Name       : ",students[i]["name"])
                print("student id : ",students[i]["student_id"])
                print("branch     : ",students[i]["branch"])
                print("section    : ",students[i]["section"])
                print("year       : ",students[i]["year"])
                print("---------")
                found=True
                break
        if found==False:
            print("student not found")

    elif choice==4:
        while True:
            update=int(input("enter id of the student to update details : "))
            found1=False
            choice1=0
            for i in range(len(students)):
                if students[i]["student_id"]==update:
                    choice1=int(input("enter 1 to change name 2 change id 3 to change branch 4 change section 5 to change year"))
                    if choice1==1:
                        students[i]["name"]=input("enter new name")
                    elif choice1==2:
                        students[i]["student_id"]=int(input("enter new student id"))
                    elif choice1==3:
                        students[i]["branch"]=input("enter new branch : ")
                    elif choice1==4:
                        students[i]["section"]=input("enter new section")
                    elif choice1==5:
                        students[i]["year"]=input("enter new year")
                    found1==True
                    print("student updated successfully")
                    break
            if found1==False:
                print("student not found")
            break
    elif choice==5:
        print(len(students))
    elif choice==7:
        id=int(input("enter id of the student to be deleted"))
        found2=False
        for i in range(len(students)):
            found2=True
            if students[i]["student_id"]==id:
                del students[i]
                print("student deleted successfully")
                break
        if found2==False:
            print("student not found")
    elif choice==6:
        break
    else:
        print("Invalid choice : ")
    choice=int(input("enter 1 to add 2 to display 3 to search 4 to update 5 to find total number of students 6 to exit 7 to delete a student"))
   
    
