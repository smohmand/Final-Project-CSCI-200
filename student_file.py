"""
File name: student_file.py 
Problem Description: Mini Registrar system
Author: Shaheer Mohmand
Course: Introduction To Computers and programming
Professor: Dr. Lingma Lu
First_Create Date: 4-18-2026
Version: 2.0
File linked to other files: Mohmand_main.py
File linked to this: utility_file.py/students.csv/enrollment.csv
"""
#________________________________________________________________
# While writing this program, I used Generative AI(CoPilot) to help to debug syntax errors, and to brainstorm the logic
#________________________________________________________________


#importing different all the files/funtions/methods that are necesery for this project
import csv
import random
import os
from datetime import datetime
import utililty_file
from utililty_file import upload_students

#print admin credentials before logging in
students = upload_students()
print("\n --- Authorized Students ---")
print("=" * 85)
print(f"{'Full Name':<25} | {'Username':<20} | {'Email':<20} | {'Password':<20}")
print("=" * 85)


for student in students:
    full_name = f"{student['First']} {student['Last']}"
    print(f"{full_name:<25} | {student['User']:<20} | {student['Email']:<20} | {student['Pass']:<20}")
    print("-" * 85)

attempts = 0
maximum_attempts = 5

while attempts < maximum_attempts:
    username = input("\nUserName: ")
    password = input("Password: ")

    found = False

    for student in students:
        if student['User'] == username and student['Pass'] == password:
            print("Login Successfully. Welcome", username)
            found = True
            break 

    if found:
        break 

    attempts += 1
    if attempts < maximum_attempts:
        print(f"Wrong username or password. {maximum_attempts - attempts} attempts left.")
    else:
        print("Too many failed attempts. Your account has been locked.")
        exit()


while True:
    #Student dashboard
    print("\nWelcome to Education.edu")
    print("\n--- Student Dashboard ---")
    print("----- Course Menu -----")
    print("1. View All Courses")
    print("2. Enroll in Course")
    print("3. View Enrolled Courses")
    print("4. Sign Out")
    print("-----------------------")



    attempts = 0
    # 1. Ask for the menu choice (max 5 attempts)
    while attempts < 5:
        try:
            user_input = int(input("Enter a number between 1 - 4: "))
            if 1 <= user_input <= 4: # 1 - 4
                print(f"Success! You selected option {user_input}")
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
        print("\n" + "="*145)
        # Table Header
        print(f"{'COURSE NAME':<40} | {'INSTRUCTOR':<25} | {'EMAIL':<35} | {'COURSE #':<10} | {'Class Size'}")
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
        print("Showing all courses...")


#----------------------------------------------------------------------------------------
    elif user_input == 2:

        enrollment_counts = utililty_file.get_enrollment_counts()

        #View The cousres 
        print("\n" + "="*145)
        # Table Header
        print(f"{'COURSE NAME':<25} | {'INSTRUCTOR':<20} | {'COURSE #':<10} | {'MAX':<5} | {'OPEN':<5}")
        print("-" * 145)
        
        all_courses = []

        try:
            with open('course.csv', 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header row
                for row in reader:
                    # Calculate seats using your helper dictionary
                    course_name = row[0] # Course Name
                    course_instuctor = row[1] # Instructor
                    course_number  = row[3] # Course Number
                    course_max  = int(row[4]) # Class Size

                    seats_taken = enrollment_counts.get(course_number, 0)
                    open_seats = max(0, course_max - seats_taken)
                    
                    # Print using your formatting style
                    # Fixed order: Name | Instructor | Number | Max | Open
                    print(f"{course_name:<25} | {course_instuctor:<20} | {course_number:<10} | {course_max:<5} | {open_seats:<5}")

                    
                    # Add to your list for the enrollment check below
                    all_courses.append(row)
        except FileNotFoundError:
            print("No course records found. Please add a course first.")

        # Enrollment
        print("--- Enroll in Course ---")
        course_to_enroll = str(input("Enter the course number you wish to enroll: "))
        student_user_name = username 
        already_enrolled = False
        

        # 1. Check if already enrolled
        if os.path.exists('enrollments.csv'):
            with open('enrollments.csv', 'r') as en_file:
                en_reader = csv.reader(en_file)
                for row in en_reader:
                    if len(row) > 1:
                        if row[0] == student_user_name and row[1] == course_to_enroll:
                            already_enrolled = True

        if already_enrolled:
            print("Error: You are already enrolled.")

        else:
            course_found = False
            for course in all_courses:
                if course[3] == course_to_enroll:
                    course_found = True

                    capacity = int(course[4])

                    current_taken = enrollment_counts.get(course_to_enroll, 0)

                    if current_taken >= capacity:
                        print(f"Error: Course {course_to_enroll} is full! ({seats_taken}/{capacity})")
                        
                    else:
                        file_exists = os.path.isfile('enrollments.csv')
                        with open('enrollments.csv', 'a', newline='') as en_file:
                            writer = csv.writer(en_file)
                            if not file_exists:
                                writer.writerow(['USERNAME', 'COURSE_NUMBER', 'ENROLL_DATE'])
                            writer.writerow([username, course_to_enroll, datetime.now().strftime("%Y-%m-%d")])
                            print(f"Success! You have enrolled in {course[0]}.")
                        break

            if not course_found:
                    print("Error: Course number not found.")
    



    elif user_input == 3:
        enrolled_courses = []
        try:
            with open('enrollments.csv', 'r') as infile:
                reader = csv.reader(infile)
                next = reader
                for row in reader:
                    if row[0] == username:
                        enrolled_courses.append((row[0], row[1], row[2]))

                        print("=" * 50)
                        print(f"Enrollment Report {username.upper()}")
                        print("=" * 50)
                        print(f"{'COURSE #':<15} | {'DATE ENROLLED'}")
                        print("-" * 50)
                        for course in enrolled_courses:
                            print(f"{course[1]:<15} | {course[2]}")


                    else:
                        print("=" * 50)
                        print(f"Enrollment Report {username.upper()}")
                        print("=" * 50)
                        print(f"\nYou are not enrolled in any class\n")
                        print("-" * 50)


        except FileNotFoundError:
            print("File did not found")

    elif user_input == 4:
        print("\n" + "-"*40)
        print("Signing out of Education.edu...")
        print("Goodbye, " + username + "!")
        print("-" * 40)
        break  # This exits the main Dashboard loop and ends the script

