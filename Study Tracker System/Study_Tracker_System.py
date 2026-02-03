import os
import json
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Total_Courses_Number = 0
Total_Lectures_Number = 0
All_Studied_Lectures_Number = 0
All_Unstudied_Lectures_Number = 0
User_Choice = 1
Subjects = {}

############################################################################
##################              Validation               ###################
############################################################################

def Validation (CName = 'Y', LName = 'Y', CrHrs = 'Y'):
    if CName != 'Y': 
        if not CName.replace(" ", "").isalnum(): print("Please don't enter symbols like @,$,&")
        elif CName.strip() == "": print("Course name cannot be empty")
        else: return 1 
    if LName != 'Y':
        if not LName.replace(" ", "").isalnum(): print("Please don't enter symbols like @,$,&")
        elif LName.strip() == "": print("Lecture name cannot be empty")
        else: return 1
    if CrHrs != 'Y':
        if CrHrs < 9 and CrHrs > 0: return 1
        else: print("Please enter number between 1 and 9")

############################################################################
##################           System Functions            ###################
############################################################################

def Add_Course():
    global Total_Courses_Number
    Course_Name = input("Enter course name: ").title().strip()
    if Validation(CName = Course_Name) == 1:
        with open("Data.json", "r", encoding = "utf-8") as Data:
            Subjects = json.load(Data)
        if Course_Name in Subjects:
            print("This course already exists")
        else:     
            try:
              Credit_Hours = int(input("Enter the number of credit hours for this course: "))
            except ValueError:
                print("Credit hours must be a number")
                return
            if Validation(CrHrs = Credit_Hours) == 1:
                Subjects[Course_Name] = {
                "CrHrs": Credit_Hours,
                "Total Lectures": 0,
                "Studied Lectures": 0,
                "Unstudied Lectures": 0,
                "Lectures": {}
                }
                with open("Data.json", "w") as Data:
                    json.dump(Subjects, Data, indent=4, ensure_ascii = False)
                Total_Courses_Number += 1
                print("Course added successfully")

############################################################################

def Add_Lecture():
    global Total_Lectures_Number
    global All_Studied_Lectures_Number
    global All_Unstudied_Lectures_Number
    Course_Name = input("Enter course name: ").title().strip()
    if Validation(CName = Course_Name) == 1:
        with open("Data.json", "r", encoding = "utf-8") as Data:
            Subjects = json.load(Data)
        if Course_Name in Subjects:
            Lecture_Name = input("Enter lecture name: ").capitalize().strip()
            if Validation(LName = Lecture_Name) == 1:
                if Lecture_Name in Subjects[Course_Name]["Lectures"]:
                    print("This lecture already exists")
                else:
                    Lecture_State = input("Enter lecture state (Studied / Unstudied): ").capitalize().strip()
                    if Lecture_State == "Studied":
                        Subjects[Course_Name]["Lectures"][Lecture_Name] = Lecture_State
                        Subjects[Course_Name]["Total Lectures"] += 1
                        Total_Lectures_Number += 1
                        Subjects[Course_Name]["Studied Lectures"] += 1
                        All_Studied_Lectures_Number += 1
                        print(f"Lecture '{Lecture_Name}' added to course '{Course_Name}' successfully")
                    elif Lecture_State == "Unstudied":
                        Subjects[Course_Name]["Lectures"][Lecture_Name] = Lecture_State
                        Subjects[Course_Name]["Total Lectures"] += 1
                        Total_Lectures_Number += 1
                        Subjects[Course_Name]["Unstudied Lectures"] += 1
                        All_Unstudied_Lectures_Number += 1
                        print(f"Lecture '{Lecture_Name}' added to course '{Course_Name}' successfully")
                    else: print("Invalid input, Please enter Studied / Unstudied only")
                    with open("Data.json", "w") as Data:
                        json.dump(Subjects, Data, indent=4, ensure_ascii = False)
        else: print("Course not found")

############################################################################

def View_Data():
    global Total_Courses_Number 
    global Total_Lectures_Number 
    global All_Studied_Lectures_Number 
    global All_Unstudied_Lectures_Number
    with open("Data.json", "r", encoding = "utf-8") as Data:
            Subjects = json.load(Data)
    
    print("1- View all courses with their data\n"
        "2- View number of courses\n"
        "3- View number of all lectures\n"
        "4- View number of studied lectures for all courses\n"
        "5- View number of unstudied lectures for all courses\n"
        "6- View number of studied lectures for a specific course\n"
        "7- View number of unstudied lectures for a specific course\n"
        "8- View lectures of a specific course")
    
    try:
        User_Choice = int(input("Your choice: "))
    except ValueError:
        print("Please enter a valid number")
        return
    
    match User_Choice:
        case 1:
            if not Subjects:
                print("No courses found, Please add a course first")
            else:
                for course_name, course_data in Subjects.items():
                    print(f"Course: {course_name}, "
                        f"Credit Hours: {course_data['CrHrs']}, "
                        f"Total Lectures: {course_data['Total Lectures']}, "
                        f"Studied Lectures: {course_data['Studied Lectures']}, "
                        f"Unstudied Lectures: {course_data['Unstudied Lectures']}")
        case 2: print(f"Number of courses is: {Total_Courses_Number}")  
        case 3: print(f"Number of lectures is: {Total_Lectures_Number}")
        case 4: print(f"Number of all studied lectures is: {All_Studied_Lectures_Number}")
        case 5: print(f"Number of all unstudied lectures is: {All_Unstudied_Lectures_Number}")
        case 6:
            Course_Name = input("Enter course name: ").title().strip()
            if Course_Name in Subjects:
                print(f"Number of studied lectures of {Course_Name} is {Subjects[Course_Name]['Studied Lectures']}")
            else: print("Course not exist")
            
        case 7:
            Course_Name = input("Enter course name: ").title().strip()
            if Course_Name in Subjects:
                print(f"Number of unstudied lectures of {Course_Name} is {Subjects[Course_Name]['Unstudied Lectures']}")
            else: print("Course not exist")
            
        case 8:
            Course_Name = input("Enter course name: ").title().strip()
            if not Subjects[Course_Name]["Lectures"]:
                print("No lectures found, Please add a course first")
            else:
                if Course_Name in Subjects:
                    print(f"Lectures of {Course_Name}:")
                    for lecture_name, studied in Subjects[Course_Name]["Lectures"].items():
                        status = "Studied" if studied == "Studied" else "Not Studied"
                        print(f"- {lecture_name}: {status}")
                else: print("Course not found")
        case _: print("Invalid Choice")

############################################################################

def Edit_Data():
    global All_Studied_Lectures_Number
    global All_Unstudied_Lectures_Number
    print("1- Edit course name\n"
        "2- Edit lecture name for a specific course\n"
        "3- Edit state of a lectures (studied or not studied) for a specific course")
    try:
        User_Choice = int(input("Your choice: "))
    except ValueError:
        print("Please enter a valid number")
        return
    with open("Data.json", "r", encoding = "utf-8") as Data:
            Subjects = json.load(Data)
    match User_Choice:
        case 1:
            if not Subjects:
                print("No courses found, Please add a course first")
            else:
                Course_Name = input("Enter old course name: ").title().strip()
                if Course_Name in Subjects:
                    New_Course_Name = input("Enter new course name: ").title().strip()
                    if New_Course_Name in Subjects: print("Course already exists")
                    else:
                        if Validation(CName = New_Course_Name) == 1:
                            Subjects[New_Course_Name] = Subjects.pop(Course_Name)
                            print(f"{Course_Name} name changed successfully to {New_Course_Name}")
                else: print("Course not found")

        case 2:
            if not Subjects:
                print("No courses found, Please add a course first")
            else:
                Course_Name = input("Enter course name: ").title().strip()
                if Course_Name in Subjects:
                    Lecture_Name = input("Enter old lecture name: ").capitalize().strip()
                    if not Subjects:
                        print("No Lectures found, Please add a course first")
                    else:
                        if Lecture_Name in Subjects[Course_Name]["Lectures"]:
                            New_Lecture_Name = input("Enter new lecture name: ").capitalize().strip()
                            if New_Lecture_Name in Subjects[Course_Name]["Lectures"]: print("Lecture already exists")
                            else:
                                if Validation(LName = New_Lecture_Name) == 1:
                                    Subjects[Course_Name]["Lectures"][New_Lecture_Name] = Subjects[Course_Name]["Lectures"].pop(Lecture_Name)
                                    print(f"Lecture '{Lecture_Name}' name changed successfully from {Lecture_Name} to {New_Lecture_Name} in {Course_Name}")
                        else: print("Lecture not found")
                else: print("Course not found")

        case 3:
            if not Subjects:
                print("No courses found, Please add a course first")
            else:
                Course_Name = input("Enter course name: ").title().strip()
                if not Subjects[Course_Name]["Lectures"]:
                    print("No lectures found, Please add a course first")
                else:
                    Lecture_Name = input("Enter lecture name: ").capitalize().strip()
                    Lecture_State = input("Enter lecture state (Studied / Unstudied): ").capitalize().strip()
                    if Course_Name in Subjects:
                            if Lecture_Name in Subjects[Course_Name]["Lectures"]:
                                if Subjects[Course_Name]["Lectures"][Lecture_Name] != Lecture_State:
                                    if Lecture_State == "Studied": 
                                        All_Studied_Lectures_Number += 1
                                        All_Unstudied_Lectures_Number -= 1
                                        Subjects[Course_Name]["Lectures"][Lecture_Name] = Lecture_State
                                    elif Lecture_State == "Unstudied": 
                                        All_Unstudied_Lectures_Number += 1
                                        All_Studied_Lectures_Number -= 1
                                        Subjects[Course_Name]["Lectures"][Lecture_Name] = Lecture_State
                                    else: print("Invalid input, Please enter Studied / Unstudied only")
                                    print(f"Lecture {Lecture_Name} state changed successfully to {Lecture_State} in {Course_Name}")
                                else: print(f"The lecture state is already {Lecture_State}")
                            else: print("Lecture not found")
                    else: print("Course not found")
        case _: print("Invalid Choice")
    with open("Data.json", "w") as Data:
        json.dump(Subjects, Data, indent=4, ensure_ascii = False)

############################################################################

def Delete_Data():
    global Total_Courses_Number 
    global Total_Lectures_Number 
    global All_Studied_Lectures_Number 
    global All_Unstudied_Lectures_Number 
    print("1- Delete course\n"
        "2- Delete lecture\n"
        "3- Delete all data")
    try:
        User_Choice = int(input("Your choice: "))
    except ValueError:
        print("Please enter a valid number")
        return
    with open("Data.json", "r", encoding = "utf-8") as Data:
            Subjects = json.load(Data)
    match User_Choice:
        case 1:
            if not Subjects:
                print("No courses found, Please add a course first")
            else:
                Course_Name = input("Enter course name: ").title().strip()
                print(f"Are you sure you want to delete {Course_Name}?")
                User_Choice = input("Y for yes, any other button to cancel: ").upper().strip()
                if User_Choice == "Y":
                    if Course_Name in Subjects:
                        del Subjects[Course_Name]
                        Total_Courses_Number -= 1
                        print(f"{Course_Name} deleted successfully")
                    else: print("Course not found")
                else: print("Cancelled")

        case 2:
            if not Subjects:
                print("No courses found, Please add a course first")
            else:
                Course_Name = input("Enter course name: ").title().strip()
            if not Subjects[Course_Name]["Lectures"]:
                print("No lectures found, Please add a course first")
            else:
                Lecture_Name = input("Enter lecture name: ").capitalize().strip()
                print(f"Are you sure you want to delete {Lecture_Name} from {Course_Name}?")
                User_Choice = input("Y for yes, any other button to cancel: ").upper().strip()
                if User_Choice == "Y":
                    if Course_Name in Subjects:
                        if Lecture_Name in Subjects[Course_Name]["Lectures"]:
                            Total_Lectures_Number -= 1
                            if Subjects[Course_Name]["Lectures"][Lecture_Name] == "Studied": All_Studied_Lectures_Number -= 1
                            else: All_Unstudied_Lectures_Number -= 1
                            del Subjects[Course_Name]["Lectures"][Lecture_Name]
                            print(f"Lecture '{Lecture_Name}' deleted successfully from {Course_Name}")
                        else: print("Lecture not found")
                    else: print("Course not found")
                else: print("Cancelled")
        
        case 3:
            if not Subjects:
                print("No data found")
            else:
                print("Are you sure you want to delete all data in the system?")
                User_Choice = input("Y for yes, any other button to cancel: ").upper().strip()
                if User_Choice == "Y":
                    Subjects.clear()
                    Total_Courses_Number = 0
                    Total_Lectures_Number = 0
                    All_Studied_Lectures_Number = 0
                    All_Unstudied_Lectures_Number = 0
                    print("All data deleted successfully")
                else: print("Cancelled")
        case _: print("Invalid Choice")
    with open("Data.json", "w") as Data:
        json.dump(Subjects, Data, indent=4, ensure_ascii = False)

############################################################################
##################                Main                   ###################
############################################################################

while (User_Choice != 0):

    print("1- Add course\n"  
        "2- Add lecture\n"    
        "3- View data\n"     
        "4- Edit data\n"    
        "5- Delete data\n"   
        "0- Exit")            
    try:
        User_Choice = int(input("Your choice: "))
    except ValueError:
        print("Please enter a valid number")
        continue

    
    match User_Choice:
        case 1: Add_Course()
        case 2: Add_Lecture()
        case 3: View_Data()
        case 4: Edit_Data() 
        case 5: Delete_Data()     
        case 0: print("Thanks for using Study Tracker")
        case _: print("Invalid Choice")
