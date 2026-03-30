from funciones import *
option="x"
inventory={}
while option!="8":
    print("==STUDENT MANAGEMENT==")
    print("==MAIN MENU==")
    option=input("1. Add new student"+
             "\n2. Show all students"+
             "\n3. Search students"+
             "\n4. Update students"+
             "\n5. Delete student"+
             "\n6. Save CSV"+
             "\n7. Upload CSV"+
             "\n8. Exit"+
             "\n Please enter your choice: "
             )
    match option:
        case "1":
            clave=len(inventory)
            inventario=(create(inventory,clave))
            print(inventory)
            
        case "2":
            read(inventory)
        case "3":
            search_student(inventory)
        case "4":
            update(inventory)
        case "5":
            delete(inventory)
        case "6":
            print("Save CSV")
        case "7":
            print("Upload CSV")
        case "8":
            print("Thank you for using our program") 
        case _:
            print("Invalid option, please only enter numbers from 1 to 8")


