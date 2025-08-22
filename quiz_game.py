print("Welcome to my quiz!")

playing = input("Do you want to play? : ")

if playing != "yes":
    quit()
print("Lets Begin!")

ans = input("What does CPU stand for ?")

if ans == "central processing unit":
    print("Correct")
else:
    print("Incorrect")
