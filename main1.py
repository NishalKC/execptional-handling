# file = open("hello.txt", "w")
# file.write("hello , I am Nishal")

from pathlib import Path

def redfileandfolder():
    path = Path("./files")
    items = list(path.rglob("*"))
    print("existed files are")
    for i , item in enumerate(items):
        print(f"{i+1}: {item}")

print("press 1 for creating file: ")
print("press 3 for reading file: ")
print("press 5 for updating file: ")
print("press 7 for deleting file: ")

def change_title():
    redfileandfolder()
    old_title = input("which file yu want to change: ")
    new_title = input("chang your file name to: ")
    file = Path(f"./files/{old_title}")
    file.rename(f"./files/{new_title}")

def add_desc():
    redfileandfolder()
    file_to_change= input("file you want to change: ")
    read_file = open(f"./files/{file_to_change}", "r")
    print("old description is :-")
    print("-",read_file.read())
    add_desc = input("add deacription: ")
    file = open(f"./files/{file_to_change}", 'a')
    file.write(add_desc)

def change_desc():
    redfileandfolder()
    file_to_change = input("which file you want to change: ")
    print("old description is:-")
    red_file = open(f"./files/{file_to_change}", "r")
    print("-",red_file.read())
    file = open(f"./files/{file_to_change}", "w")

    new_desc = input("New description : ")
    file.write(new_desc)
try:
    crud = int(input("choose: "))
    def create():
        title =input("Write title: ")
        desc = input("Write description: ")
        file = open(f"./files/{title}.txt", "w")
        file.write(desc)
    def read():
        filename = input("Which file do you want to read: ")
        read = open(f"./files/{filename}", "r")
        print(f"description of {filename}")
        print("-",read.read())
    def update():
        print("press 1 for changing title")
        print("press 3 for changing desc")
        print("press 5 for adding desc")
        order = int(input("choose: "))
        if order == 1 :
            change_title()     
        elif order ==3:
            change_desc()
        elif order == 5 :
            add_desc()
        else:
            raise ValueError("unvalid choose")

        
    def delete():
        file_to_Del = input("which file you want to delete: ")
        file = Path(f"./files/{file_to_Del}")
        if file.exists():
            file.unlink()
            print(f"{file_to_Del} has been deleted sucesfully")
        else:
            print(f"{file_to_Del} has not found in /files folder")
        
    if crud ==1:
        redfileandfolder()
        create()
    elif crud ==3:
        redfileandfolder()
        read()
    elif crud ==5:
        redfileandfolder()
        update()
    elif crud== 7:
        redfileandfolder()
        delete()
    else:
        raise ValueError("unvalid choose")
except Exception as err:
    print(f"an error occur as {err}")