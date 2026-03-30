#Validate numbers
def validate_numbers(message):
    valido = False
    while not valido:
        try:
            print(message)
            num=int(input(":"))
            if num >= 0:
                valido = True
            else:
                print("The number cannot be negative.")
        except ValueError:
            print("You must enter a valid number.")
    return num
#validate empty field
def validate_field(message):
    text=""
    while text=="":
        print(message)
        text=input(":")
        if text=="":
            print("The field must not be empty, please try again")
    return text

    
#Create dictionary from dictionary
def create(inventory,clave):
    message="How many students do you want to add to the system?"
    n=validate_numbers(message)
    i=1
    while i<=n:
        clave = clave+1
        message="Enter the student's name"
        name=validate_field(message)
        message="Enter the student's age"
        age=validate_numbers(message)
        message="Enter the student's course or program"
        course=validate_field(message)
        message="Enter the student's status: (Active/Inactive)"
        state=validate_field(message)
        inventory[clave] = {"student_name":name,"student_age":age, "student_course":course,"state_estudiante":state}
        i=i+1
        print("-----------------------------------------")
    print(inventory)
    return inventory
#Show dictionary of dictionary
def read(inventory):
    clave=len(inventory)
    if clave == 0:
        print("Empty inventory")
    else:
        print("==Inventory==\n")
        for clave, datos in inventory.items():
            name=datos["student_name"]
            age=datos["student_age"]
            course=datos["student_course"]
            state=datos["state_estudiante"]
            tupla=(name,age,course,state)
            print("Student ID:", clave)
            print("Student's name: ", tupla[0],
                "\nStudent's age: ", tupla[1],
                "\nStudent course or program:  ", tupla[2],
                "\nStudent status: ", tupla[3],
                "\n")
            print("-----------------------------------------")
#Search in dictionary dictionary
def search_student(inventory):
    clave=len(inventory)
    if clave == 0:
        print("Empty inventory")
        print("-----------------------------------------")
    else:
        option="x"
        while option!="3":
            print("How do you want to search for the student?")
            option=input("1. Id: "+
                    "\n2. Name: "+
                    "\n3. Back"+
                    "\n Please enter your choice: "
                    )
            print("-----------------------------------------")
            match option:
                case "1":
                    print("Search by ID: ")
                    message="Enter the ID to search for."
                    searched_id=validate_numbers(message)
                    valid=inventory.get(searched_id, "The provided data was not found")
                    print(valid)
                    if valid!="The provided data was not found":
                        valid=searched_id
                    print("-----------------------------------------")
                    return valid
                case "2":
                    print("Search by student name:")
                    message="Enter the name of the student to search for"
                    name_buscado=validate_field(message)
                    valid = "The provided data was not found"
                    name=""
                    for clave, product in inventory.items():
                        if product["student_name"] == name_buscado:
                            name=product["student_name"]
                            age=product["student_age"]
                            course=product["student_course"]
                            state=product["state_estudiante"]
                            valid=clave
                            id_=int(list(inventory.values()).index(product))+1
                            lista=[name,age,course,state]
                            
                    if name==name_buscado:
                        print("Student ID: ", id_)
                        print("Student's name: ", lista[0],
                                            "\nStudent's age: ", lista[1],
                                            "\nStudent course or program: ", lista[2],
                                            "\nStudent status: ", lista[3],
                                            "\n")
                        print("-----------------------------------------")
                        return valid
                    else:
                        print(valid)
                        return valid
                case "3":
                    print("-----------------------------------------")
                    break
                case _:
                    print("Invalid option, please only enter numbers from 1 to 3")
                    print("-----------------------------------------")
#Actualizar campos
def update(inventory):
    print("Student Update: ")
    print("Please first find the ID or name to update...")
    id_actualizado=search_student(inventory)
    if id_actualizado!="The provided data was not found":
        option="x"
        while option!="6":
            print("What do you want to update about the student?")
            option=input("1. Student's name. "+
                    "\n2. Student's age. "+
                    "\n3. Student's course or program. "+
                    "\n4. state del estudiante. "+
                    "\n5. Student's state."+
                    "\n6. Back"+
                    "\n Please enter the option you wish to choose:")
            print("-----------------------------------------")
            for clave, product in inventory.items():
                match option:
                    case "1":
                        if clave == id_actualizado:
                            message="Please enter the student's new name"
                            name=validate_field(message)
                            product["student_name"]=name
                            print("-----------------------------------------")
                    case "2":
                        if clave == id_actualizado:
                            message="Please enter the student's new age"
                            age=validate_numbers(message)
                            product["student_age"]=age
                            print("-----------------------------------------")
                    case "3":
                        if clave == id_actualizado:
                            message="Please enter the new student course or program"
                            course=validate_field(message)
                            product["student_course"]=course
                            print("-----------------------------------------")
                    case "4":
                        if clave == id_actualizado:
                            message="Please enter the student's new status"
                            state=validate_field(message)
                            product["state_estudiante"]=state
                            print("-----------------------------------------")
                    case "5":
                        if clave == id_actualizado:
                            message="Please enter the student's new name"
                            name=validate_field(message)
                            message="Please enter the student's new age"
                            age=validate_numbers(message)
                            message="Please enter the new student course or program"
                            course=validate_field(message)
                            message="Please enter the student's new status "
                            state=validate_field(message)
                            inventory[clave] = {"student_name":name,"student_age":age, "student_course":course,"state_estudiante":state}
                            print("-----------------------------------------")
                    case "6":
                        print("-----------------------------------------")
                        break
                    case _:
                        print("Invalid option, please only enter numbers from 1 to 6")
                        print("-----------------------------------------")
#Eliminar campos
def delete(inventory):
    print("Elimination of students")
    print("Please first search for the ID or name to delete...")
    id_eliminado=search_student(inventory)
    print(id_eliminado)
    if id_eliminado!="The provided data was not found":
        print("All fields in the ID will be deleted: ", id_eliminado)
        op="x"
        while op!="S".upper() and op!="N".upper():
                    op = input("Do you want to delete them? (S/N): ").upper()
                    if op != "S".upper() and op!="N".upper():
                        print("Incorrect data entered, please only enter 'S' or 'N'")
                    if op=="S".upper():
                        del inventory[id_eliminado]
                        print("Deleted fields")
                    elif op=="N".upper():
                        print("Fields not deleted")
                        continue
        print("-----------------------------------------")
