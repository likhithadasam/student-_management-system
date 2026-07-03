def add():
    d={}
    d["name"]=      input("name       : ")
    d["student_id"]=int(input("student id : "))
    d["branch"]=    input("branch     : ")
    d["section"]=   input("section    : ")
    d["year"]=      input("year       : ")
    return d
def display():
    print("name : ",d["name"])
    print("student: ",d["student_id"])
    print("branch : ",d["branch"])
    print("section : ",d["section"])
    print("year : ",d["year"])
    
