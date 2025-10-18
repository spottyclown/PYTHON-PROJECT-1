# Interactive Quiz Game

name = input("\n Hi there! Please input your name: \n")
print(f"\n Hello {name}!, let's play a little game!\n")

score = 0

print("What's the capital of Nigeria? \n")
print("A. Niger")
print("B. America")
print("C. Abuja")
ans1 = input("What is the correct answer?: ").upper()
if ans1 == "C":
    print("\nCorrect!")
    score = score + 1
else:
    print("\n Incorrect. The answer is C. ")

print("What's two in Spanish? \n")
print("A. Tres")
print("B. Dos")
print("C. Uno")
ans2 = input("What is the correct answer?: ").upper()
if ans2 == "B":
    print("\nCorrect")
    score = score + 1
else:
    print("\n Incorrect, The correct answer is B. ")


print("\n What's the tallest mountain in the world?")
print("A. Mt. Kilimanjaro")
print("B. Mt. Everest")
print("C. Olumo rocks")
ans3 = input(" \n What is the correct answer?: ").upper()
if ans3 == "B":
    print("\nCorrect")
    score = score + 1
else:
    print("\n Incorrect. The correct answer is B.")


    check = input("Wanna see your score?: ")
    if check.lower() == "yes":
        print(f"{name}, you got a total of {score} marks")
    else: 
        print("Please check it!")
      
    if score == 3:
        print(f"Well-done {name}!")
    elif score == 2:
        print(f"Nice work {name}!")
    elif score == 1:
        print(f"There's always a next time {name}!")
    else:
        print("I hope you had fun!")
      



