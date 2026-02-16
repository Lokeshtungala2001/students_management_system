class Students:

    def __init__(self,id,name,age,course,marks):
        self.id=id
        self.name=name
        self.age=age
        self.course=course
        self.marks=marks 
        

    def display(self):
        print(f"ID: {self.id} | Name: {self.name} | Age: {self.age} | Course: {self.course} | Marks: {self.marks}")

    
    students=[]

    def add_student(self):
        id=int(input("Enter student ID: "))
        name=input("Enter student name: ")
        age=int(input("Enter student age: "))
        course=input("Enter student course: ")
        marks=int(input("Enter student marks: "))

        student=Students(id,name,age,course,marks)
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):
        if not self.students:

            print("No students found.")
        else:
            for student in self.students:
                student.display()
                print("------------------------------------------------------------")     

    def search_student(self):
        search_id=int(input("Enter student ID to search: "))
        found=False
        for student in self.students:
            if student.id==search_id:
                student.display()
                found=True
                break
        if not found:
            print("Student not found.") 

    def delete_student(self):
        delete_id=int(input("Enter student ID to delete: "))
        found=False
        for student in self.students:
            if student.id==delete_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                found=True
                break
        if not found:
            print("Student not found.") 


    def update_student(self):
        update_id=int(input("Enter student ID to update: "))
        found=False
        for student in self.students:
            if student.id==update_id:
                name=input("Enter new name: ")
                age=int(input("Enter new age: "))
                course=input("Enter new course: ")
                marks=int(input("Enter new marks: "))

                student.name=name
                student.age=age
                student.course=course
                student.marks=marks

                print("Student updated successfully!")
                found=True
                break
        if not found:
            print("Student not found.")                            

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    choice=int(input("Enter your choice: "))

    students=Students(0,"",0,"",0)

    if choice==1:
        students.add_student()
    elif choice==2:
        students.view_students()
    elif choice==3:
        students.search_student()
    elif choice==4:
        students.delete_student()
    elif choice==5:
        students.update_student()
    elif choice==6:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")    