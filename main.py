from pathlib import Path
import shutil

def create_folder():
    try:
        name = input("Please tell the name of folder:- ")
        p  = Path(name)
        p.mkdir()
        print("Folder created successfully")
    except Exception as err:
        print(f"Sorry an error occured as {err}")

def read_file_folder():
    p = Path("")
    items = list(p.rglob('*'))
    for i, v in enumerate(items):
        print(f"{i+1} : {v}")  

def update_folder():
    try:
        read_file_folder()
        old_name = input("please tell which folder to update: " )
        p = Path(old_name)
        if p.exists() and p.is_dir():
            new_name = input("Enter the new name for folder: ")
            new_p = Path(new_name)
            if not new_p.exists():
                p.rename(new_p)
                print("Your folder name is updated successfully")
            else:
                print("A folder or file with that name already exists")
        else:
            print("Sorry no such folder exists")
    except Exception as err:
        print(f"An error occured as {err}")

def delete_folder():
    try:
        read_file_folder()
        name = input("Enter the name of the folder you want to delete: ")
        p = Path(name)
        if p.exists() and p.is_dir():
            shutil.rmtree(p)
            print("Folder deleted successfully")
        else: 
            print("No such folder exists")
    except Exception as err:
        print("An Error occured as {err}")

def create_file():
    try:
        read_file_folder()
        name = input("Please tell your file name: ")
        p = Path(name)
        if not p.exists():
            with open(name, "w", encoding="utf-8") as fs:
                data = input("Write what you want in this file: ")
                fs.write(data)
            print("File created successfully")
        else:
            print("This name file already exists")
    except Exception as err:
        print(f"Sorry an error occured as {err}")

def read_file():
    try:
        read_file_folder()
        name = input("please tell your file name:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(name, "r", encoding="utf-8") as fs:
                content = fs.read()
                print("Your file content is :- ")
                print(content)
        else:
            print("sorry no such file exist")
    
    except Exception as err:
        print(f"An error occured as {err}")

def update_file():
    try:
        read_file_folder()
        name = input("please tell your file name : ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("options ")
            print("1. For renaming the file")
            print("2. For appending something in the file ")
            print("3. For overwriting the file content ")
            choice = int(input("tell your choice : "))

            if choice == 1:
                new_name = input("tell your new name with extension :- ")
                new_p = Path(new_name)
                if not new_p.exists():
                    p.rename(new_p)
                    print("your file nanme is changed successfully")
                else:
                    print("sorry This name already exists")
            elif choice == 2:
                with open(name, "a", encoding="utf-8") as fs:
                    data = input("what you want to append : ")
                    fs.write(" "+ data)
                print("Data appended successfully ")
            elif choice == 3:
                with open(name, "w", encoding="utf-8") as fs:
                    data = input("what you want to overwrite : ")
                    fs.write(data)
                print("Data changed successfully ")
            else:
                print("Sorry, invalid option")
    except Exception as err:
        print(f"An error occured as {err}")
    

def delete_file():
    try:
        read_file_folder()
        name = input("tell your file name with extension : ")
        p = Path(name)
        if p.exists() and p.is_file():
            p.unlink()
            print("file Deleted successfully")
        else:
            print("sorry no such file exist")
    
    except Exception as err:
        print(f"An error occured as {err}")


while True:
    print("Options:- ")
    print("1. Create a Folder")
    print("2. Read files and folders")
    print("3. Update the folder")
    print("4. Delete the folder")
    print("5. Create a file")
    print("6. Read a file")
    print("7. Update a file")
    print("8. Delete a file")
    print("0. Exit the program")

    try:
        choice = int(input("Enter your option: "))
    except ValueError:
        print("Please enter a number")
        continue

    if choice == 0:
        print("Goodbye")
        break

    if choice == 1:
        create_folder()
    elif choice == 2:
        read_file_folder()
    elif choice == 3:
        update_folder()
    elif choice == 4:
        delete_folder()
    elif choice == 5:
        create_file()
    elif choice == 6:
        read_file()
    elif choice == 7:
        update_file()
    elif choice == 8:
        delete_file()
    else:
        print("Please choose a valid option")
