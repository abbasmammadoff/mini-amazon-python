from storage import load_json, save_json
from users import user_shopping_menu, admin_edit_menu


USERS_FILE = "users.json"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin"


def main_menu():
    while True:
        print("Welcome to the Mini-Amazon\nE-commerce service.")
        print("Chose one of the options below:")
        print("1. Register")
        print("2. Login (User)")
        print("3. Login (Admin)")
        print("4. Exit")

        user_choice = input("Enter your choice: ").strip()

        if user_choice == "1":
            register_menu()
        elif user_choice == "2":
            user_menu()
        elif user_choice == "3":
            admin_menu()
        elif user_choice == "4":
            print("Thank you for your time!\nGoodbye!")
            break
        else:
            print("///////////////////////////\n"
                  "Please enter a valid option.\n"
                  "///////////////////////////")


def admin_menu():
    print("Welcome to admin panel.")
    username = input("Admin username: ").strip()
    password = input("Admin password: ").strip()

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        print("///////////////////////\n"
              "Admin login successful.\n"
              "///////////////////////")
        admin_edit_menu()
    else:
        print("////////////////////\n"
              "Admin login failed.\n"
              "////////////////////")


def user_menu():
    print("Please enter username and password:")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    users = load_json(USERS_FILE, [])

    for user in users:
        if user["username"] == username and user["password"] == password:
            print("///////////////////////\n"
                  "User login successful.\n"
                  "///////////////////////")
            user_shopping_menu(username)
            return
    print("//////////////////////////////////\n"
          "Username or password is incorrect.\n"
          "//////////////////////////////////")


def register_menu():
    while True:
        print("Enter Username and Password for registration:")
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        if len(password) < 8:
            print("///////////////////////////////////////\n"
                  "Password must be at least 8 characters.\n"
                  "///////////////////////////////////////")
            continue


        users = load_json(USERS_FILE)

        for user in users:
            if user["username"] == username:
                print("////////////////////////\n"
                      "Username already exists.\n"
                      "////////////////////////")
                break


        else:
            users.append({

                "username": username,

                "password": password

            })
            save_json(USERS_FILE, users)
            print("/////////////////////////\n"
                  "Registration successful.\n"
                  "////////////////////////")
            break


if __name__ == "__main__":
    main_menu()