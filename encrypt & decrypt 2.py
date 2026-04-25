

#ENCRYPT/DECRYPT CODE

import getpass

print("CREATE A PASSWORD.")
print("CHOOSE AN OPTION TO USE")
print("(N)UMBER OR (L)ETTER")

print("CREATE A PASSWORD.")
print("CHOOSE AN OPTION TO USE")
print("(N)UMBER OR (L)ETTER")
choice = input("Choose N or L: ")

if choice == "N":
    print("Input your password down below")
    password = int(getpass.getpass("Input a code: "))
    confirm_password = int(getpass.getpass("Confirm passcode: "))

elif choice == "L":
    print("Input your password down below")
    password = getpass.getpass("Input a password: ")
    confirm_password = getpass.getpass("Confirm password: ")

else:
    print("Invalid choice. Please choose N or L.")
    exit()

if password == confirm_password:
    print("Password created!")
    entered = getpass.getpass("Enter your password to continue: ")or int(input('Enter your password to continue:'))
    if str(entered) == str(password):
        print("Access granted! Welcome.")
    else:
        print("Wrong passcode! Access denied.")
        exit()
else:
    print("Not the same as password, check and confirm.")


print("="*80)
print("      PEDRO SECRET CODES ENCRYPT AND DECRYPT")
print("="*80)


alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

#print(f"\n📋 I know {len(alphabet)} letters!")
print("-"*35)
print("  CHOOSE A MENU FROM 1-3")
running = True
while running == True:
    print("\n" + "-" * 35)
    print("  Menu:")
    print("1- ENCRYPT")
    print("2- DECRYPT")
    print("3- QUIT")
    choice = input(" Choose 1-3: ")

    # ENCRYPT
    if choice == "1":
        message = input("  ENTER A MESSAGE TO ENCRYPT: ").lower()
        shift = int(input("Enter shift number (1-25): "))
        encrypt_text = ""                   

        for char in message:            
            if char in alphabet:
                pos = alphabet.index(char)
                new_pos = (pos + shift) % 26
                encrypt_text += alphabet[new_pos]
            else:
                encrypt_text += char               
        print("Encrypted:", encrypt_text)       

    # DECRYPT
    elif choice == "2":
        message = input("  ENTER THE ENCRYPTED MESSAGE: ").lower()
        shift = int(input("Enter shift number (1-25): "))
        result = ""                             

        for letter in message:
            if letter in alphabet:
                pos = alphabet.index(letter)
                new_pos = (pos - shift) % 26
                result += alphabet[new_pos]

            else:
                result += letter

        print(f"🔓 Decrypted: {result}")

    # QUIT
    elif choice == "3":
        running = False

        print(" THANKS AND BYE ")

    else:
        print("INVALID OPTION CHOICE")
