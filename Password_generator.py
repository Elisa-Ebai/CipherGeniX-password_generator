print("====================================================")
print("CipherGeniX - Password Generator")
print("====================================================")
print()
print()

name = input("Enter your first name: ")
favourite_word = input("Enter your favourite word: ")
password_length = int(input("Enter the length for your required password: "))

if password_length<8:
    print("Warning: This is not a secure password length. Please enter a length greater than or equal to 8")
    print()
    password_length=int(input("Enter the length for your required password: "))

else:
    print()
    print("Your password length is acceptable.")


uppercase_letters= ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
lowercase_letters= ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
numbers=["0","1","2","3","4","5","6","7","8","9"]
characters =["!","@","#","$","*"]
all_characters = uppercase_letters + lowercase_letters + numbers + characters

length_of_all_characters=len(all_characters)

import secrets

password=""                                                     #reate an empty string to store the generated password
for i in range(password_length):                                #Repeats the instuctions for the number of times specified by the user(their reqired passord length)
    selected_character=secrets.choice(all_characters)           #selects a single character from the list
    password= password + selected_character                     #adds the selected character to the password string

print()
print(password)
print()
has_lowercase=False                                             #Means we havent found an lowercase letter (Initially, all switches are OFF (False))
has_uppercase=False                                             #Means we havent found an uppercase letter
has_numbers=False                                               #...
has_character=False

for character in password:
    if character in uppercase_letters:
        has_uppercase=True
    if character in lowercase_letters:
        has_lowercase=True
    if character in numbers:
        has_numbers=True
    if character in characters:
        has_character=True

if has_uppercase:
    print("Password has atleast one uppercase")

if has_lowercase:
    print("Password has atleast one lowercase")

if has_numbers:
    print("Password has atleast one number")

if has_character:
    print("Password has atleast one character")


if has_uppercase and has_lowercase and has_numbers and has_character:
    print()
    print("Your password is secure and meets all the requirements for a strong password")


    


