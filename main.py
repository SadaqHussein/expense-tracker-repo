from tkinter import Tk
from tkinter import messagebox
from login import login 
from project import Personalfinanceapp
from login import login,get_userid

def main():
    if login():
        userid = get_userid()
        if userid is not None:
            app = Personalfinanceapp(userid)
    else:
        messagebox.showerror('Error','A problem occured')

if __name__ == '__main__':
    main()
    
