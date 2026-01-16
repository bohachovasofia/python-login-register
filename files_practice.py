

def register(username, password):
    with open("users.txt", "a") as f:
        f.write(username + ":" + password + "\n")
def login(username, password):
    success = False
    search = username + ":" + password
    try:
        with open("users.txt", "r") as f:
            for line in f:
                if line.strip() == search:
                    success = True
                    break
        if success:
            print(f"Welcome back, {username}!")
        else:
            print(f"Sorry, {username} is not registered.")
    except FileNotFoundError:
        print(f"Sorry, the file is not found")
while True:
    print("\n * " + 7*" - -" + " *")
    print("\nWelcome! Please, enter the number : ")
    print("\n1 - Register")
    print("\n2 - Login")
    print("\n3 - Exit")
    print("\n* " + 7* " - -" + " *\n")
    try:
            choice = int(input(">..."))
            if choice == 3:
                break
            if choice == 1:
                register(input("Username:"), input("Password: "))
            if choice == 2:
                login(input("Username:"), input("Password: "))
    except ValueError:
        print("Please enter a number, and try again")
        continue
