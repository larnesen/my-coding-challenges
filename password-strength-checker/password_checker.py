import string


running = True
security = ""

while running:

    password = input("Enter your password: ")


    length = False
    uppercase = False
    numbers = False
    special = False
    special_chars = string.punctuation

    if len(password) >= 8:
        length = True

    for character in password:
        if character.isupper():
            uppercase = True
        if character.isdigit():
            numbers = True
        if character in special_chars:
            special = True

    

    if length == False:
        print("The password needs to be at least 8 characters")
    elif uppercase == False:
        print("The password needs to include uppercase letters")
    elif numbers == False:
        print("The password needs to include numbers")
    elif special == False:
        print("The password needs to include special characters")


    if length == True and uppercase == True and numbers == True and special == True:
        print("Your new password is: ", password)
        running = False

