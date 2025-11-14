character = input("enter any character")
print(character)
if len(character)>1:
    print("invalid input")
else:
    if character>="a" and character<="z":
        print("It is a letter in the alphabet")
    elif character>="A" and character<="Z":
        print("it is a letter in the alphabet")
    else:
        print("This character is not in the alphabet")