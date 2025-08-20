import tkinter as tk
import sqlite3
from tkinter import messagebox
import subprocess
import sys

DB_PATH = 'user.db'#Creates a connection to the database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

#Global variable for userid 
logged_in_user_id = None

#Retrieves the users login details
def register():
    create_username =  create_username_entry.get()
    create_password = create_password_entry.get()
    confirm_password = confirm_password_entry.get()

    if not create_username or not create_password:
        messagebox.showerror('Error','All fields must not be left empty')
        return
    
    if create_password != confirm_password:
        messagebox.showerror('Error','Passwords do not match')
        return
    
    try:
        cursor.execute('INSERT INTO User (Username,Password) VALUES(?,?)',(create_username,create_password))
        #Executes a SQL query to insert the users username and password as records in the User table
        conn.commit()
        #Makes permenant all changes made in the transaction 
        messagebox.showinfo('Success','Account created successfully')
        show_login_screen()
    except sqlite3.IntegrityError:
        #Ensures that the user doesnt create a username that already exists
        messagebox.showerror('Error','Account already exists')
    


def login():
    global logged_in_user_id
    username = username_entry.get()
    password = password_entry.get()
    try:
        #connects to the database
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        # Fetch user ID if credentials are correct
        cursor.execute("SELECT userid FROM User WHERE Username = ? AND Password = ?", (username, password))
        user = cursor.fetchone()
        if user:
            logged_in_user_id = user[0] # Store user ID globally
            messagebox.showinfo('Success', 'Login successful')
            open_main_app()
        else:
            messagebox.showerror('Error', 'Invalid username or password')

    except sqlite3.Error as e:
        messagebox.showerror('Error', f'Database error: {e}')


def get_userid():
    return logged_in_user_id

#If the username and password is valid the main program is displayed
def open_main_app():
    try:
        global conn, logged_in_user_id
        if logged_in_user_id is None:
            messagebox.showerror('Error','Userid is not found')
        
        conn.close()
        root.destroy()
        #passes the current userid as a command line argument
        subprocess.run([sys.executable, 'project.py',str(logged_in_user_id)], check=True)
        
    except Exception as e:
        messagebox.showerror('Error',f'Failed to open the personal finance application')

#deletes every widget in the login page 
def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


def show_login_screen():
    clear_screen()
    global username_entry,password_entry

    title_label = tk.Label(root,text = 'Login',font = ('Ariel',30,'bold'),fg='#e6f8fa',bg = '#3f3b3a')
    title_label.pack(pady=10)

    username_label = tk.Label(root,text = 'username',fg='#e6f8fa',bg= '#3f3b3a')
    username_label.pack(pady = 5)
    username_entry = tk.Entry(root)
    username_entry.pack(pady = 5)

    password_label = tk.Label(root,text = 'password',fg = '#e6f8fa',bg = '#3f3b3a')
    password_label.pack(pady=5)
    password_entry = tk.Entry(root,show = '*')
    password_entry.pack(pady=5)

    login_button  = tk.Button(root,text = 'Login',command = login)
    login_button.pack(pady=5)

    register_button = tk.Button(root,text = 'register',command =show_register_screen)
    register_button.pack(pady=6)

def show_register_screen():
    clear_screen()
    global create_username_entry, create_password_entry, confirm_password_entry
    title_label = tk.Label(root,text = 'Register',font = ('Ariel',30,'bold'),fg='#e6f8fa',bg = '#3f3b3a')
    title_label.pack(pady=10)

    create_username_label = tk.Label(root,text = 'Create username:',fg='#e6f8fa',bg= '#3f3b3a')
    create_username_label.pack(pady = 5)
    create_username_entry = tk.Entry(root)
    create_username_entry.pack(pady=5)

    create_password_label = tk.Label(root,text = 'Create password:',fg='#e6f8fa',bg= '#3f3b3a')
    create_password_label.pack(pady = 5)
    create_password_entry = tk.Entry(root,show = '*')
    create_password_entry.pack(pady=5)

    confirm_password_label = tk.Label(root,text = 'Confrim password:',fg='#e6f8fa',bg= '#3f3b3a')
    confirm_password_label.pack(pady = 5)
    confirm_password_entry = tk.Entry(root,show='*')
    confirm_password_entry.pack(pady=5)
    
    register_button = tk.Button(root, text='Register', command=register)
    register_button.pack(pady=5)

    back_button = tk.Button(root, text='Back to Login', command=show_login_screen)
    back_button.pack(pady=5)



    

root = tk.Tk()
root.title('login system')
root.geometry('500x500')
root.configure(bg = '#3f3b3a')

show_login_screen()
root.mainloop()