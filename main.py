class StudentProfile:
    platform = "KodNest"
    total_students = 0

    #constructor
    def __init__(self,student_id,name,branch,score):
        self.student_id=student_id
        self.name=name
        self.branch=branch
        self.__score=score
        StudentProfile.total_students+=1
    
    # Score getter
    @property
    def score(self):
        return self.__score

    # Score setter
    @score.setter
    def score(self,new_score ):
        if 0<=new_score<=100:
            self.__score=new_score
        else:
            print("Invalid score. Score must be between 0 and 100.")

  
    # Static method to validate score
    @staticmethod
    def is_valid_score(score):
        return 0<=score<=100

    # Static method to normalize name
    @staticmethod
    def normalize_name(name):
        return name.strip().title()
    
    # Instance method to get placement status
    def get_placement_status(self):
        if self.__score>=80 and self.__score<=100:
            placement_status="Placement Ready"
        elif self.__score>=60 and self.__score<80:
            placement_status="Needs More Practice"
        else:
            placement_status="Not Ready"
        return placement_status

    # Instance method to display profile
    def display_profile(self):
        print("Student ID : ",self.student_id)
        print("Name : ",self.name)
        print("Branch : ",self.branch)
        print("Score : ",self.score)
        print("Placement Status : ",self.get_placement_status())
        print("Platform : ",StudentProfile.platform)
    
    # Alternative constructor
    @classmethod
    def from_string(cls,data):
        student_id,name,branch,score=data.split(',')
        name = cls.normalize_name(name)
        score = int(score)
        return cls(student_id,name,branch,int(score))
    # Class method
    @classmethod
    def change_platform(cls,new_platform):
        cls.platform=new_platform
    # Class method
    @classmethod
    def show_total_students(cls):
        print(f"Total Students: {StudentProfile.total_students}")

students = []

while True:

    print("===== Student Placement Tracker =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Score")
    print("4. Change Platform")
    print("5. Show Total Students")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Option 1: Add Student
    if choice == "1":

        student_data = input("Enter student details: ")

        try:
            student_id, name, branch, score = student_data.split(",")

            # Check duplicate ID
            duplicate = False

            for student in students:
                if student.student_id == student_id.strip():
                    duplicate = True
                    break

            if duplicate:
                print("Student ID already exists.")

            else:
                # Convert score before creating object
                score = int(score)

                # Validate score before creating object
                if StudentProfile.is_valid_score(score):

                    student = StudentProfile.from_string(student_data)

                    students.append(student)

                    print("Student added successfully.")

                else:
                    print("Invalid score. Score must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter data in this format:")
            print("StudentID,Name,Branch,Score")

    # Option 2: Display All Students
    elif choice == "2":

        if len(students) == 0:
            print("No students found.")

        else:
            for student in students:
                student.display_profile()

    # Option 3: Update Student Score
    elif choice == "3":

        student_id = input("Enter Student ID: ")
        new_score = int(input("Enter New Score: "))

        found = False

        for student in students:

            if student.student_id == student_id:

                found = True

                # Update using score property
                old_score = student.score

                student.score = new_score

                # Check whether score was valid
                if student.score != old_score or new_score == old_score:

                    if StudentProfile.is_valid_score(new_score):
                        print("Score updated successfully.")
                        print("Updated Score:", student.score)
                        print(
                            "Updated Status:",
                            student.get_placement_status()
                        )

                break

        if found == False:
            print("Student not found.")

    # Option 4: Change Platform
    elif choice == "4":

        new_platform = input("Enter the new platform name: ")

        StudentProfile.change_platform(new_platform)

        print("Platform changed successfully.")

    # Option 5: Show Total Students
    elif choice == "5":

        StudentProfile.show_total_students()

    # Option 6: Exit
    elif choice == "6":

        print("Thank you for using the Student Placement Tracker.")
        break

    # Invalid choice
    else:

        print("Invalid choice. Please select an option from 1 to 6.")

    print()

    
