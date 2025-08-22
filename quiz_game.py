print("Welcome to my quiz!")

playing = input("Do you want to play? : ")

if playing.lower() != "yes":
    quit()
print("Lets Begin!")

ans = input("What does CPU stand for ?")
if ans.lower() == "central processing unit":
    print("Correct")
else:
    print("Incorrect")

ans = input("What does GPU stand for ?")
if ans.lower() == "graphic processing unit":
    print("Correct")
else:
    print("Incorrect")

ans = input("What does RAM stand for ?")
if ans.lower() == "random access memory":
    print("Correct")
else:
    print("Incorrect")
