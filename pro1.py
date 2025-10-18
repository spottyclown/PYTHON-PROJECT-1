# user data collector and validator

database = []
i = 0

while i < 2:
    # User's name'
    user_input = input("Please enter a your name: ")

    # User age
    user_age = int(input("Please enter your age: "))

    # User lang
    user_lang = input("What is your fav Programming Language?: ")

    skill_list = {
        "Python", "JavaScript", "Java", "C++", "C#", "Go", "Rust", "R", "SQL", "HTML", "CSS", "TypeScript", "PHP", "Ruby", "Swift", "Kotlin", "MATLAB", "Bash", "PowerShell"
        }
    # User password
    user_password = input("Please enter your password: ")

    # Simple calculator... calculated
    print(f"I made a basic calculator for you {user_input.capitalize()}!")
    num1 = int(input("Please enter a number: "))
    num2 = int(input("Please enter another number: "))
    operation = input("Please enter an operation (+, -, *, /): ")
    result = num1 + num2 if operation == "+" else num1 - num2 if operation == "-" else num1 * num2 if operation == "*" else num1 / num2 if operation == "/" else "Invalid operation"

    # Looping through a list of favorite foods
    user_fav_food = input("Please enter your favorite foods seperated by commas: ")
    food_list = user_fav_food.split(",")


    # Storage
    user_data = {
        "name": user_input,
        "age": user_age,
        "lang": user_lang,
        "password": user_password,
        "Calculator": {
            "num1": num1,
            "num2": num2,
            "operation": operation,
            "Result": result
        },

         "Favfood": [food.strip().capitalize() for food in food_list]

        }

    database.append(user_data)
    i += 1

    # if i > 3:
    #   break

print("\n Your database is full.")
print(f"\n You have {len(database)} records stored.")

while True: 
    record_num = int(input("\nPlease enter a record number to view(Enter 1, 2 or 3 or 0 to exit): "))

    if record_num == 0:
        print("Exiting record viewer. Adios!")
        break

    if 1 <= record_num <= len(database):
        selected_record = database[record_num - 1]
        print(f"\nRecord {record_num}:")

#  Output

        print(f"\nHello, {selected_record['name'].capitalize()}!")

        age = selected_record['age']
        print(f"\n {age} is an {'even' if user_age % 2 == 0 else 'odd'} number.")
           

# for lang in skill_list:
        langg = selected_record['lang']
        if langg.capitalize() in skill_list:
            print(f"\n {langg.capitalize()} is a cool fav")
        else:
            print(f"\n{langg.capitalize()} is not a valid programming language.")

      # for calculator
        calc = selected_record['Calculator']
        print(f"\nResult: {calc['num1']} {calc['operation']} {calc["num2"]} = {calc['Result']}")

        password = selected_record['password']
        if len(password) >= 8 and any(char.isdigit() for char in password) and any(char.isupper() for char in password):
            print(f"\n{password} is a strong password")
        else:
            print("\nInvalid Password")

        favv_food = selected_record['Favfood']
        print(f"\nYour favorite foods are: {', '.join(favv_food)}")

    else:
        print("\nInvalid record number.")
       
  
         
