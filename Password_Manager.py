
def save_password():
    website = input("Enter website name: ")
    user = input("Enter user name: ")
    password = input("Enter your password: ")

    with open ("password.txt", "a") as file :
        file.write(f"{website} | {user} | {password} \n")

        print("Password saved! ")

def view_password():
    try:
        with open("password.txt", "r") as file:
            print("\n Saved Passwords: \n")
            for line in file:
                print(f"{line.strip()} \n")
    except FileNotFoundError:
        print("No passwords to view: ")

while True:
    choice = input("Do you want to (view/add password or (q)uit:  ").lower()

    if choice == 'view':
        view_password()
    elif choice == "add":
        save_password()
    elif choice == 'q':
        print("Your are leaving the program have a nice day: ")

    else:
        print("That Option not available!: ")