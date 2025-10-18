# Teacher grade recicording system

print("\nHi There, Please Sign Up!")
# database
teacher_login_details = []
student_details_stored = []

# teacher sign up
teacher_name = input("\nFirst Name: ")
teacher_last_name = input("Last Name: ")

# password validity
while True:
    teacher_password = input("\nCreate a 4-character password with at least an uppercase letter and a digit: ")
    if (
        len(teacher_password) == 4
        and any(char.isupper() for char in teacher_password)
        and any(char.isdigit() for char in teacher_password)
    ):
        print("\nSign up Complete!")
        break
    else:
        print("\nInvalid password. Please try again.")

# teacher login
while True:
    teacher_login_name = input("\nUsername: ")
    teacher_login_password = input("Password: ")
    if teacher_login_name == teacher_name + ' ' + teacher_last_name and teacher_login_password == teacher_password:
        print("\nLogin Successful!")
        break
    else:
        print("\nInvalid details, please re-enter details")

    # teacher login storage
teacher_login_storage = {
    "Name" : teacher_name + ' ' + teacher_last_name,
    "Password" : teacher_password
    }
    
teacher_login_details.append(teacher_login_storage)

# storing login details in a text file
# file = open('teacher_login_details.txt' ,'a')       
# file.write(str(teacher_login_details) + '\n')
# file.close()

# Students logging
print("\nPlease Record Student's Information: ")

while True:
    student_name = input("\nStudent's Name: ")

    print("\nPlease Record Student's Subjects(Max 5 subjects): ")

    student_subjects = {
        "subject1": input("\nSubject 1: "),
        "subject2": input("\nSubject 2: "),
        "subject3": input("\nSubject 3: "),
        "subject4": input("\nSubject 4: "),
        "subject5": input("\nSubject 5: ")  
    }
    students_subjects = [subject for subject in student_subjects.values() if subject]
    student_scores = {}
    for i, subject in enumerate(students_subjects):
        score = float(input(f"\nScore for {subject}: "))
        student_scores[f"\nscore{i+1}"] = score

    # score validity
    if all(0 <= score <= 100 for score in student_scores.values()):
        print("\nScores recorded successfully.")
    else:   
        print("\nInvalid score entered. Please enter scores between 0 and 100.")
        continue

        # student's information storage
    students_storage = {
        "Student Name" : student_name,
        "Student Subjects" : students_subjects,
        "Student Scores" : student_scores
    }

    # average score calculation
    average_score = sum(student_scores.values()) / len(student_scores)
    print(f"\nThe average score for {student_name} is: {average_score:.2f}")
    if average_score >= 70:
        print(f"\nExcellent Performance")
    else:
        print(f"\nNeeds Improvement")
        
    student_details_stored.append(students_storage)

        # storing student details in a text file
    anoth_file = open('grades.csv' , 'a')
    anoth_file.write(str(students_storage) + '\n')
    anoth_file.close()

    print(f"\nStudent {student_name} has been recorded successfully.")
 
    # ask if user wants to record another student
    ask_inp = input("\nWould you like to record more information? please type 'yes' or 'no': ")
    if ask_inp.lower() == 'no':
       print("\nOkay!")
        # break
    elif ask_inp.lower() == 'yes':
        continue    
    else:
        print("\nInvalid Input")
        continue
        break

    # general summary
# while True:
    view_summary = input("\nWould you like to view all recorded students? Please type 'yes' or 'no': ")
    if view_summary.lower() == 'no':
        print("\nOkay!")
    elif view_summary.lower() == 'yes':
        print("\nHere are the recorded students: ")
        for student in student_details_stored:
            print(student)
    else:
        print("\nInvalid Response. Please type 'yes' or 'no'")         

    # logging out
    log_out = input("\n Would you like to log out? Please input 'yes' or 'no': ")
    if log_out.lower() == 'yes':
        print("\nYou have successfulluy logged out! Bye!")
        break
    elif log_out.lower() == 'no':
        print("\nOkay!")
        print("\nPlease restart the program to log in more students.")
        print("\nLogin Details:")
        print(teacher_login_details)
    else:
        print("\nInvalid Response. Please input 'yes' or 'no'")    
    



