#This is a CLI to-do list manager!
from pathlib import Path
import os

#------------------------------------------------------
# Small functions to make my life easier
#------------------------------------------------------
def cls():
    os.system('cls')

def pause():
    print("\n\n")
    os.system("pause")


#------------------------------------------------------
# main functions
#------------------------------------------------------

def getFiles(): # returns the names of the files as a list
    folder_path = Path('data')
    files = [f.name for f in folder_path.iterdir()]
    return files
    
def readFile():
    cls()
    files = getFiles()
    print("Notes: \n")
    print("\n".join(files))
    toOpen = input("\n Enter the name of the file you want to open: ")
    if toOpen in files:
        with open("data\\"+toOpen, "r") as f:
            print(f.read())
    else: 
        print("File not found!")
    pause()
    
def createFile():
    cls()
    noteTitle = input("Title : ")
    
    cls()
    print("type donegg to create note \n", noteTitle, "\n\n")
    
    lines = []
    
    while True:
        line = input()
        if line.strip() ==  "donegg":
            break
        lines.append(line)
    text = "\n".join(lines)
    
    with open("data\\"+noteTitle, "w") as f:
        f.write(text)
        
def deleteFile():
    cls()
    files = getFiles()
    print("Notes: \n")
    print("\n".join(files))
    toOpen = input("\n Enter the name of the file you want to delete: ")
    if toOpen in files:
        with open("data\\"+toOpen, "r") as f:
            print(f.read())
        choice = input("\n Confirm delete? y/n: ")
        if choice.lower() == 'y':
            os.remove("data\\"+toOpen)
            print("File deleted!")
        else:
            print("File NOT deleted!")
            
    else: 
        print("File not found!")
    pause()
    
def MainLoop():
    while True:
        cls()
        print("Choose your option \n")
        print("1) Create new note")
        print("2) Read Note")
        print("3) Delete Note")
        print("4) Exit\n\n")
        
        choice = int(input("Enter choice number: "))
        
        match choice:
            case 1:
                createFile()
            case 2:
                readFile()
            case 3:
                deleteFile()
            case 4:
                exit()
if __name__ == "__main__":
    MainLoop()
