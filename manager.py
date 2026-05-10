master = "admin123"

check = input("Enter Master Password: ")

if check != master:
    print("Wrong Password: ")
    exit()
    
import json
import os
from cryptography.fernet import Fernet

def load_key():
    return open("secret.key", "rb").read()

key = load_key()
fernet = Fernet(key)

if not os.path.exists("passwords.json"):
    with open("passwords.json", "w") as file:
        json.dump({}, file)

def load_passwords():
    with open("passwords.json", "r") as file:
        return json.load(file)

def save_passwords(data):
    with open("passwords.json", "w") as file:
        json.dump(data, file, indent=4)

def add_password():
    website = input("Enter Website: ")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    encrypted_password = fernet.encrypt(password.encode()).decode()

    data = load_passwords()

    data[website] = {
        "username": username,
        "password": encrypted_password
    }

    save_passwords(data)

    print("Password Saved Successfully!")

def view_passwords():
    data = load_passwords()

    if not data:
        print("No passwords stored.")
        return

    for website, info in data.items():
        decrypted_password = fernet.decrypt(
            info["password"].encode()
        ).decode()

        print("\nWebsite:", website)
        print("Username:", info["username"])
        print("Password:", decrypted_password)

def search_password():
    website = input("Enter website to search: ")

    data = load_passwords()

    if website in data:
        info = data[website]

        decrypted_password = fernet.decrypt(
            info["password"].encode()
        ).decode()

        print("\nWebsite:", website)
        print("Username:", info["username"])
        print("Password:", decrypted_password)

    else:
        print("Website not found!")

def delete_password():
    website = input("Enter website to delete: ")

    data = load_passwords()

    if website in data:
        del data[website]
        save_passwords(data)
        print("Deleted Successfully!")

    else:
        print("Website not found!")

while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Delete Password")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        search_password()

    elif choice == "4":
        delete_password()

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid Choice!")