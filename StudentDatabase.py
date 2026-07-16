class StudentDatabase:
    student_list = []

    @classmethod
    def add_student(cls,student):
        cls.student_list.append(student)

    @classmethod
    def get_all_student(cls):
         return cls.student_list    

class Student:
    def __init__(self,student_id,name,department,is_enrolled=False):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled

        StudentDatabase.add_student(self)   

            #  getter methods

    def get_student_id(self):
         return self.__student_id   
    def get_name(self):
         return self.__name 
    def get_department(self):
         return self.__department
    def get_enrollment_status(self):
         return self.__is_enrolled

        #  student methods

    def enroll_student(self):
            if  self.__is_enrolled :
                print("Student is already enrolled.")
            else:
                 self.__is_enrolled = True
                 print("Student enrolled successfully.")    

    def drop_student(self):
         if  not self.__is_enrolled:
             print("Student is not enrolled.")    
         else:
              self.__is_enrolled = False
              print("Student dropped successfully.")      

    def view_student_info(self):
         print(f"ID: {self.__student_id}, "
               f"Name: {self.__name}, "
               f"Department: {self.__department}, "
               f"Enrolled: {self.__is_enrolled}"
               )


# Manual Student Creation

Student(101,"Sumon","ICE",False)
Student(102,"Siyam","EEE",False)
Student(103,"Ayesha","CSE",False)


while True :
     print("\n==== Student Management System ====")
     print("1. View All Students")
     print("2. Enroll Student ")
     print("3. Drop Student ")
     print("4. Exit ")


     choice = input("Enter your choice : ")

     if choice == "1":
           students = StudentDatabase.get_all_student()
           
           if len(students)==0:
                print("No student found")
           else:
                for student in students:
                     student.view_student_info()


     elif choice == "2":
          try:
                student_id = int(input("Enter Student ID: "))
          except ValueError :
               print("Please enter a valid student id.")
               continue  

          found = False

          for student in StudentDatabase.get_all_student():
               if student.get_student_id()==student_id:
                    student.enroll_student()
                    found = True
                    break

          if not found:
               print("Invalid Student ID: ")


     elif choice == "3":
          try:
               student_id = int(input("Enter Student ID: "))
          except ValueError:
                print("Please enter a valid student id.")
                continue 

          found = False

          for student in StudentDatabase.get_all_student():
               if student.get_student_id()==student_id:
                    student.drop_student()
                    found = True
                    break

          if not found:
               print("Invalid Student ID: ")    

     elif choice == "4":
          print(" Thank You for using Student Management System.")     
          break
     else:
          print("Invalid Choice.Please try again")       
          
     