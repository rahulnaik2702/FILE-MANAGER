from pathlib import Path
import os

def viewfiles():
    try:
        files=os.listdir()
        for file in files:
            print(file)
    except Exception as err:
        print("an error as",err)
def createfile():
    try:
        name=input("pls enter the file name:-")
        path=Path(name)
        if not path.exists():
            with open(path,"w") as fs:
                data=input("what do you want to write:-")
                fs.write(data)
            print("file created.")
        else:
            print("file already exists.")
    except Exception as err:
        print("an error as",err)

def readfile():
    try:
        name=input("pls tell the name of file:-")
        path=Path(name)
        if path.exists():
            with open(path,"r") as fs:
                content=fs.read()
                print("your file content is",content)
        else:
            print("such file not found.")
    except Exception as err:
        print("an error as",err)

def updatefile():
    try:
        name=input("pls tell your file name:")
        path=Path(name)

        if path.exists():
            print("OPERATIONS!!")
            print("1. FOR RENAME THE FILE")
            print("2. FOR APPEND THE FILE")
            print("3. FOR OVERWRITE THE FILE")

            choice=int(input("PRESS FOR NEXT:"))

            if choice==1:
                new_name=input("enter the file:")
                new_path=Path(new_name)
                if not new_path.exists():
                    path.rename(new_path)
                    print("file is renamed!!!")
                else:
                    print("file not found.")

            elif choice==2:
                with open(path,"a") as fs:
                    data=input("NOW YOU CAN APPEND IN FILE:")
                    fs.write(" /n"+data)
                print("append the file!!")
            
            elif choice==3:
                with open(path,"w") as fs:
                    data=input("NOW YOU CAN WRITE IN FILE:")
                    fs.write(" /n"+data)
                print("overwriten the file!!")
    except Exception as err:
        print("an error as",err)

        
def deletefile():
    try:
        name=input("tell the file name:")
        path=Path(name)
        if path.exists():
            path.unlink()
            print("file is deletd.")
        else:
            print("no file found")
    except Exception as err:
        print("an error as",err)

print("press 1 for VIEWFILES")
print("press 2 for CREATing file.")
print("press 3 for READing file.")
print("press 4 for UPDATing file.")
print("press 5 for DELETing file.")


a=int(input("/ntell the number:"))


if a==1:
    viewfiles()
elif a==2:
    createfile()
elif a==3:
    readfile()
elif a==4:
    updatefile()
elif a==5:
    deletefile()
else:
    print("check your input and try again!!")
