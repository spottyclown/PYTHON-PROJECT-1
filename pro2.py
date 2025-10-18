# login and task manager

record = []
login_details = []
# User SIGN UP
intern_name = input("Please enter your name: ")

while True:
    intern_password = input("\nPlease enter an 4 character password: must include at least a number and an uppercase: ")
    if len(intern_password) == 4 and any(char.isdigit() for char in intern_password) and any(char.isupper() for char in intern_password):
        print(f"\nWelcome {intern_name.capitalize()}! Your account has been created.")
        break
    else:
        print("\nInvalid Password. Please re-enter password")

# USER LOGIN
print("\nPlease login to continue")
while True:
    login_name = input("\nName: ")
    login_password = input("\nPassword: ")
    

    if login_name == intern_name and login_password == intern_password:
        print(f"\nLogin successful! Welcome back {intern_name.capitalize()}!")
        break
    else:
        print("\nInvalid credentials. Please try again.")

user_login_stored = {
    'name': intern_name,
    'password': intern_password
}

login_details.append(user_login_stored)

file = open('login_details.txt', 'a')
file.write(str(login_details) + '\n')
file.close()


# print(login_details)


# User TASK LOG
print("\nPlease log your tasks for today")
while True:
        task_name = input("\nTask Name: ")
        task_description = input("\nTask Description: ")
        task_time = float(input("\nTime spent (in hours): "))
        convert_time = task_time * 60

        if convert_time >= 240:
            print(f"\nWay to go {intern_name.capitalize()}! you worked for {convert_time} minutes!")
        else:
            print(f"\nMore energy tomorrow {intern_name.capitalize()}, you only worked for {convert_time} minutes.")

        task_storage = {
            'name' : task_name,
            'description' : task_description,
            'time' : task_time,
            'time in minutes' : convert_time
        }
        record.append(task_storage)

        print(f"\nTask '{task_name}' logged successfully!")

        another_file = open('task_file.txt', 'a')
        another_file.write(str(task_storage) + '\n')
        another_file.close()

        repeated = input("\nWould you like to log in more tasks? please type 'yes' or 'no': ")
        if repeated.lower() == 'no':
                print("\nComplete!")
                break 
        elif repeated.lower() != 'yes':
            print("\nInvalid Response. Please type 'yes' or 'no' ")   

 # Daily summary
while True:         
    intern_view = input("\nWould you like to view all your tasks for today? Please type 'yes' or 'no': ")
    if intern_view.lower() == 'no':
        print(f"\nOkay {intern_name.capitalize()}!")
    elif intern_view.lower() == 'yes':
        print("\nHere are your tasks for today: ")
        for task in record:
            print(task)
    else:
        print("\nInvalid Response. Please type 'yes' or 'no' ") 


    # Signing out
    sign_out = input("\nWould you like to sign out? Please type 'yes' or 'no': ")

    if sign_out.lower() == 'yes':
        print(f"\nYou have successfully signed out.! Goodbye! {intern_name.capitalize()} ")
        break
    elif sign_out.lower() == 'no':
        print(f"\nOkay {intern_name.capitalize()}!")
        print("\nWould you like to enter more tasks?")
        print("\nPlease restart the program to log in more tasks.")
        print("\nlogin details: ")
        print(login_details)
    else:
        print("\nInvalid Response. Please type 'yes' or 'no' ")





              
               








