# Simple Authentication and Role-Based Access Control Demo

users = {
    "alice": "admin",
    "bob": "user"
}

def admin_action(role):
    if role == "admin":
        print("Access granted: Admin dashboard opened.")
    else:
        print("Access denied: Admins only.")

def user_action(role):
    if role == "user":
        print("Access granted: User profile opened.")
    else:
        print("Access denied: Users only.")

username = input("Enter username: ")

if username in users:
    role = users[username]
    print(f"Login successful. Role: {role}")

    print("\nChoose an action:")
    print("1. Admin dashboard")
    print("2. User profile")

    choice = input("Enter choice: ")

    if choice == "1":
        admin_action(role)
    elif choice == "2":
        user_action(role)
    else:
        print("Invalid choice.")
else:
    print("Login failed: User not found.")

# CIA Triad Explanation:
# This app demonstrates confidentiality because it restricts access
# to certain actions based on the user's role. Admin-only information
# is not available to regular users, and user-only areas are limited
# to users with that role.