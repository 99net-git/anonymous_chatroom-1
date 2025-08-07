import bcrypt, json

username = input("Enter new username: ")
password = input("Enter password: ")

hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

try:
    with open("users.json", "r") as f:
        users = json.load(f)
except FileNotFoundError:
    users = {}

users[username] = hashed

with open("users.json", "w") as f:
    json.dump(users, f, indent=4)

print("User added successfully!")
