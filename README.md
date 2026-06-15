# Role-Based Access Control Demo

## Project Description

This is a simple Python script that demonstrates basic authentication and role-based access control.

The program uses hardcoded users:

- alice = admin
- bob = user

After entering a username, the program checks the user's role and allows or denies access to certain actions.

## App Logic

There are two protected actions:

1. Admin dashboard  
   - Only users with the admin role can access this.

2. User profile  
   - Only users with the user role can access this.

If a user tries to access an area that does not match their role, the program denies access.

## CIA Triad Connection

This app demonstrates **confidentiality** because it limits access to information and actions based on the user's role. Regular users cannot access admin-only areas, which helps keep restricted information private.

## How to Run

1. Open the project folder.
2. Run the Python file:

```bash
python access_control_demo.py