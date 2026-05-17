"""
File name: Mohmand_main.py 
Problem Description: Mini Registrar system
Author: Shaheer Mohmand
Course: Introduction To Computers and programming
Professor: Dr. Lingma Lu
First_Create Date: 4-18-2026
Version: 2.0
File linked to other files: Mohmand_main.py
File linked to this: admin_file.py/student_file.py/utlility_file.py
"""
#________________________________________________________________
# While writing this program, I used Generative AI(CoPilot) to help to debug syntax errors, and to brainstorm the logic
#________________________________________________________________


#Run This file to test the entire program
while True:
    choice = input("Login as (student/admin): ").strip().lower()

    if choice == "student":
        import student_file   # this will run student_file.py
        break

    elif choice == "admin":
        import admin_file  # this will run utililty_file.py
        break

    else:
        print("Invalid choice. Please try again.")

