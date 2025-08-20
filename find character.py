# program of string in which find characters 
name = input("Enter the string:- ")
v = input("Enter the character:- ")
if v in name:
    print("yes character are in the name")
    print(f"On the position of {name.find(v)+1}")
else:
    print("No not present !")