import json
import os 

FILE_NAME = "students.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, 'r') as file:
        return json.load(file)
def save_data(data):
        with open(FILE_NAME, 'w') as file:
            json.dump(data, file, indent=4)
            
def add_student():
   data = load_data()
                
   name = input("Enter student name: ")
   roll = input("Enter student roll number:" )
   marks = input("Enter marks: ")
   student = {
            "name": name,
            "roll": roll,
            "marks": marks
                }
   data.append(student)
   save_data(data)
   print("Student added successfully!")
                
def view_students():
    data = load_data()
                    
    if not data:
     print("NO students found.") 
     return
                    
     for i , student in enumerate (data, start=1):
            print(f"{i}. Name: {student['name']}, Roll: {student['roll']} Marks: {student['marks']}" )
                       
def search_student():
         data = load_data()  
         roll =input("Enter roll number to search:")
                      
         for student in data:                                        
          if student['roll'] == roll:
             print("Student found:")
         return
         print("student not found.")
                            
def delete_student():
    data = load_data()
    roll = input("Enter roll number to delete:")   
    new_data = [student for student in data if student['roll'] != roll]
    
    if len(data) == len(new_data):
         print("student not found.")
    else:
        save_data(new_data)  
        print("student deleted successfully!")   
                             
def update_student():
     data = load_data()
     roll = input("Enter roll number to update:")
     for student in data:
        if student['roll'] == roll:
         student["name"] = input("Enter new name:")
        student["marks"] = input("Enter new marks:")
        save_data(data)
     print("student updated!")
     return
     print("student not found.")
                            
def main():
     while True:
         print("\n =====Student Managment system =====")
         print("1. Add student")
         print("2. view students")
         print("3. search student")
         print("4. delete student")
         print("5. uodate student")
         print("6. exit")
     
         choice  = input("Enter your choice: ")
         
         if choice == '1':
             add_student()
         elif choice =='2':
             view_students()
         elif choice == '3':
             search_student()
         elif choice == '4':
             delete_student()
         elif choice == '5':
              update_student()
         elif choice == '6':
              print("Exiting...")
              break
  
         else:  
              print("Invalid choice!")
      
if __name__ == "__main__":
     main()
                                        
                                    