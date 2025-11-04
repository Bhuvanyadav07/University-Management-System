# Creating Person Class
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_details(self):
        return f"The name is {self.name}, age is {self.age}"


# Creating Student Class
class Student(Person):
    def __init__(self, name: str, age: int, roll_no: str, branch: str, st_email: str = None):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.branch = branch
        self.st_email = st_email

    def display_details(self):
        print(super().display_details())
        return f"The student roll number is {self.roll_no} and branch is {self.branch}"


# Creating Employee Class
class Employee(Person):
    def __init__(self, name: str, age: int, emp_id: str, Dept: str, salary: int):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.Dept = Dept
        self.salary = salary

    def display_details(self):
        print(super().display_details())
        return f"The employee id is {self.emp_id}, department is {self.Dept}, salary is {self.salary}"


# Creating University class
class University:
    def __init__(self, Uni_name: str, Courses: list[str]):
        self.Uni_name = Uni_name
        self.courses = Courses
        self.Student_table = dict()
        self.Employee_table = dict()

    def add_Students(self, Std_obj: Student):
        if Std_obj.roll_no not in self.Student_table:
            self.Student_table[Std_obj.roll_no] = [Std_obj.name, Std_obj.age, Std_obj.branch, Std_obj.st_email]
            return f"Successfully {Std_obj.name} student added to university"
        else:
            return f"Student id already found"

    def add_Employee(self, Emp_obj: Employee):
        if Emp_obj.emp_id not in self.Employee_table:
            self.Employee_table[Emp_obj.emp_id] = [Emp_obj.name, Emp_obj.age, Emp_obj.Dept, Emp_obj.salary]
            return f"Successfully {Emp_obj.name} employee added to university"
        else:
            return f"Employee id already found"

    def addCourse(self, new_course):
        self.courses.append(new_course)

    def totalStudents(self, search_branch: str = None):
        if search_branch:
            for roll, details in self.Student_table.items():
                if details[2] == search_branch:  # branch check
                    print(roll, details)
        else:
            for roll, details in self.Student_table.items():
                print(roll, details)

    def totalEmployes(self):
        for emp_id, details in self.Employee_table.items():
            print(emp_id, details)


# main function
if __name__ == "__main__":
    uni = University("Vidura", ['XYZ', 'ABC', 'ECE', 'DS'])
    s1 = Student('Villain', 25, '4g5', 'PFS', 'villain@gmail.com')
    s1= Student("Faisal",20,"4b2","PJS","fai@gmail.com")

    print(uni.Uni_name)
    print(uni.add_Students(s1))

    uni.totalStudents()          # Show all students
    uni.totalStudents("PFS")     # Show only PFS students
