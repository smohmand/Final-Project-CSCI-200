
"""
File name: admin_file.py 
Problem Description: Mini Registrar system
Author: Shaheer Mohmand
Course: Introduction To Computers and programming
Professor: Dr. Lingma Lu
First_Create Date: 4-18-2026
Version: 2.0
File linked to other files: Mohmand_main.py
File linked to this: utlility_file.py/admins.csv
"""
#________________________________________________________________
# While writing this program, I used Generative AI(CoPilot) to help to debug syntax errors, and to brainstorm the logic
#________________________________________________________________


#importing different all the files/funtions/methods that are necesery for this project
import csv
import random
import os
from datetime import datetime
from utililty_file import upload_admins


#print admin credentials before logging in
admins = upload_admins()
print("\n --- Registered Admins ---")
print("-" * 40)
print(f"{'User Name':<20} | {'Password':<20}")

for admin in admins:
    print(f"{admin['user_name']:<20} | {admin['password']:<20}")
    print("-"*40)

#variables used to allow admin to enter user name and password
attempts = 0
maximum_attempts = 5

while attempts < maximum_attempts:
    username = input("Enter your user name: ")
    password = input("Enter your password: ")
 
    #check if username and password match any admin credentials
    for admin in admins:
        if admin["user_name"] == username and admin["password"] == password:
            print("Login Successfully. Welcome", username)
            attempts = 10
            break
    else:
        attempts += 1
        if attempts < maximum_attempts:
            print("Wrong user name or password. Please try again")
        
        #exit part
        else:
            print("Too many failed attempts. Your account has been locked. please try agaim later ")
            exit()

while True:

    #Admin dashboard
    print("\nWelcome to Education.edu")
    print("\n--- Admin Dashboard ---")
    print("=" *100)
    print("1. Add Student - Press one to add student")
    print("2. Add Course - Press 2 to add Course")
    print("3. View Students - Press 3 to View Students")
    print("4. View Courses - Press 4 to View Courses")
    print("5. To View Enrollment -  Press 5 to View Enrollment")
    print("6. Sign Out -  Press 6 to Sign out")
    print("-"*100)


    attempts = 0
    # 1. Ask for the menu choice (max 5 attempts)
    while attempts < 5:
        try:
            user_input = int(input("Enter a number between 1 - 6: "))
            if 1 <= user_input <= 6: # 1 - 6
                break
            else:
                print("Wrong Number, Please try again.")
        except ValueError:
            print("Please enter a valid number.")
        
        attempts += 1
        if attempts == 5:
            print("Loop finished after 5 tries, please restart")
            exit()
                

    if user_input == 1:
        while True:
            print("Add students")
            print("-"*100)

            first_name = str(input("Please enter student's first name: ")).strip()
            last_name = str(input("Please enter student's last name: ")).strip()
            date_of_birth = datetime.strptime(input("Enter birthday (MM-DD-YYYY) \nnote: if date of birth is not in the correct format, you are going to get an error and after that you must restart: "), "%m-%d-%Y").strftime("%m-%d-%Y")
            email = str(input("Enter student's email address: ")).strip()
            student_id = f"{random.randint(1, 999999999):09d}"
            password = "".join(random.sample("ABCDEFGHKLMNOPQRSTUVWYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%&", 6))
            student_user_name = first_name[0] + last_name + str(student_id)[-2:]

            # Validation check
            if not (all([first_name, last_name, email]) and "@" in email):
                print("Missing info or invalid email. Try again.")
                continue


            #save header to csv
            headers = ["First", "Last", "DOB", "Email", "ID", "User", "Pass"]
            student_data = [first_name, last_name, date_of_birth, email, student_id, student_user_name, password]

            with open('student.csv', 'a', newline='') as file:
                writer = csv.writer(file)
                if file.tell() == 0: 
                    writer.writerow(headers)
                writer.writerow(student_data)
                
            print(f"Saved! Student {first_name} {last_name}")
                
            keep_going = input("\n Would you like to exit? (yes/no) ")
            if keep_going.lower() == "yes":
                print("Exiting program.")
                break
                

    elif user_input == 2:
        while True:
            print("Add Courses")
            print("-"*100)
            course_name = str(input("Course name(Required): ")).strip()
            course_instructor = str(input("Instructor name(Required): ")).strip()
            instructor_email = str(input("Instructor email(Required): ")).strip()
            course_number = f"{random.randint(1, 99999):05d}"
            capacity = str(input("Class Size(Required): ")).strip()

            if not all([course_name, course_instructor, capacity]) and "@" in instructor_email:
                print("Missing info or invalid email. Try again.")
                continue


            #save header to csv
            headers = ["Course", " Instuctor", "Instructor Email", "Course Number", "Class Size"]
            course_data = [course_name, course_instructor, instructor_email, course_number, capacity]

            with open('course.csv', 'a', newline='') as file:
                writer = csv.writer(file)
                if file.tell() == 0: 
                    writer.writerow(headers)
                writer.writerow(course_data)
                
            print(f"Saved! course {course_name} ")
                
            keep_going = input("\n Would you like to exit? (yes/no) ")
            if keep_going.lower() == "yes":
                print("Exiting program.")
                break

    elif user_input == 3:
        print("\n" + "="*145)
        # Table Header
        print(f"{'FIRST NAME':<12} | {'LAST NAME':<12} | {'DOB':<12} | {'EMAIL':<35} | {'ID':<9} | {'USERNAME':<25} | {'PASSWORD'}")
        print("-" * 145)
        
        try:
            with open('student.csv', 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip the header row in the file
                for row in reader:
                    # Aligns each row exactly with the header above
                    print(f"{row[0]:<12} | {row[1]:<12} | {row[2]:<12} | {row[3]:<35} | {row[4]:<9} | {row[5]:<25} | {row[6]}")
        except FileNotFoundError:
            print("Error: CSV data is formatted incorrectly.")
        
        print("="*145)
        input("\nPress Enter to return to Dashboard...")
    
    elif user_input == 4:
        print("\n" + "="*145)
        # Table Header
        print(f"{'COURSE NAME':<40} | {'INSTRUCTOR':<25} | {'EMAIL':<35} | {'COURSE #':<10} | {'DESCRIPTION'}")
        print("-" * 145)
        
        try:
            with open('course.csv', 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header row
                for row in reader:

                    print(f"{row[0]:<40} | {row[1]:<25} | {row[2]:<35} | {row[3]:<10} | {row[4]}")
        except FileNotFoundError:
            print("No course records found. Please add a course first.")
        except IndexError:
            print("Error: CSV data is formatted incorrectly.")
            
        print("="*145)
        input("\nPress Enter to return to Dashboard...")


    elif user_input == 5: #  "View All Enrollments" for Admin
        print("\n" + "="*80)
        print(f"{'STUDENT USER':<20} | {'COURSE #':<15} | {'DATE ENROLLED'}")
        print("-" * 80)
        try:
            with open('enrollments.csv', 'r') as file:
                reader = csv.reader(file)
                # Check if file has a header and skip it if necessary
                header = next(reader, None) 
                
                for row in reader:
                    if len(row) >= 3:
                        print(f"{row[0]:<20} | {row[1]:<15} | {row[2]}")
        except FileNotFoundError:
            print("No enrollment records found yet.")
            
        print("="*80)
        input("\nPress Enter to return...")


    elif user_input == 6:
        print("\n" + "-"*40)
        print("Signing out of Education.edu...")
        print("Goodbye, " + username + "!")
        print("-" * 40)
        break  # This exits the main Dashboard loop and ends the script
