# program to find vovels in the string 
string = input("Enter the string:- ")
l1 = ['a','e','i','o','u']
for c in l1:
    if c in string:
        print(f"Yes vovels {c} in the string position- {string.find(c)+1}")

# another way by indexing
string = input("Enter the string:- ")
c = input("Enter character: ")
for i ,ch in enumerate(string):
    if ch == c:
        print(f"Yes character {c} in the stringa at position:- {i+1}")

#program to find vovels in string by choice 
string = input("Enter the string:- ")
while True:
    print("1. for find 'a':- ")
    print("2. for find 'e':- ")
    print("3. for find 'i':- ")
    print("4. for find 'o':- ")
    print("5. for find 'u':- ")
    print("6. For exit !")
    choice = int(input("Enter your choice:- "))

    if choice == 1:
        for i,ch in enumerate(string):
            if ch == 'a':
                print(f"Yes vovel 'a' in the string at position :- {i+1}")
        if 'a' not in string:
            print("Vovel is not in string !")


    elif choice == 2:
        for i,ch in enumerate(string):
            if ch == 'e':
                print(f"Yes vovel 'e' in the string at position :- {i+1}")
        if 'e' not in string:
            print("Vovel is not in string !")

    elif choice == 3:
        for i,ch in enumerate(string):
            if ch == 'i':
                print(f"Yes vovel 'i' in the string at position :- {i+1}")
        if 'i' not in string:
            print("Vovel is not in string !")

    elif choice == 4:
        for i,ch in enumerate(string):
            if ch == 'o':
                print(f"Yes vovel 'o' in the string at position :- {i+1}")
        if 'o' not in string:
            print("Vovel is not in string !")


    elif choice == 5:
        for i,ch in enumerate(string):
            if ch == 'u':
                print(f"Yes vovel 'u' in the string at position :- {i+1}")
        if 'u' not in string:
            print("Vovel is not in string !")

    elif choice == 6:
        print("Exiting program !")
        break

    else:
        print("invalid choice !")


# another appraoch 
string = input("Enter string:- ")
l1 = ['a','e','i','o','u']
for c in l1:
    for i,ch in enumerate(string):
        if ch == c:
            print(f"Yes vovel {c} is in string at position: {i+1}")
    if c not in string:
        print(f"Vovel {c} not in string !")
