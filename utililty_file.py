"""
File name: utility_file.py 
Problem Description: Mini Registrar system
Author: Shaheer Mohmand
Course: Introduction To Computers and programming
Professor: Dr. Lingma Lu
First_Create Date: 4-18-2026
Version: 2.0
File linked to other files: Mohmand_main.py/ admin_file.py/studentfile.py
File linked to this: Mohmand_main.py/ admin_file.py/studentfile.py/admins.csv/students.csv
"""
#________________________________________________________________
# While writing this program, I used Generative AI(CoPilot) to help to debug syntax errors, and to brainstorm the logic
#________________________________________________________________


#Import CSV
import csv
#import OS
import os

#This function reads the admin.csv and returns a list of admins
def upload_admins(filename="admins.csv"):
    admins = [] # Empty list to store admin

    #open the csv file using try/expect
    try:
        with open("admins.csv", "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file) #Read CSV line by line

            #read each row and add to the list
            for row in reader:
                admins.append(row)
            return admins
        
    except FileNotFoundError:
        print("Something went wrong, Please try again later. Thank you")
        exit() #Stop the program if the file does not exist


def upload_students(filename="student.csv"):
    students = []

    try:
        with open("student.csv", "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append(row)
            return students
            
    except FileNotFoundError:
        print("Something went wrong, Please try again later. Thank you")
        exit() #Stop the program if the file does not exist



def get_enrollment_counts():
    counts = {}
    if os.path.exists('enrollments.csv'):
        with open('enrollments.csv', 'r') as file:
            reader = csv.reader(file)
            next(reader, None) # Skip header
            for row in reader:
                course_num = row[1]
                counts[course_num] = counts.get(course_num, 0) + 1
    return counts

