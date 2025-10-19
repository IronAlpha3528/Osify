import sys
import os

def main():
    print("This code is in a testing phase,so please do not run it on your personal machines yet")
    if not sys.stdin.isatty(): #This func returns true if there is a terminal connected to this process
        from MAIN_GUI import GUI #Importing GUI file
        GUI()
        return
    
    else:
        from MAIN_CLI import CLI #Importing CLI file
        CLI()

if __name__=="__main__":
    main()