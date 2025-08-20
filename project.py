import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib import figure
import datetime
import sqlite3
import sys

if len(sys.argv) > 1:
    logged_in_user_id = int(sys.argv[1])
else:
    logged_in_user_id = None
print(f'logged in user id:{logged_in_user_id}')


#Databases
DB_PATH = 'user.db'#Creates a connection to the database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

class Expense:
    def __init__(self, expenses):
        #initializes the 'Expense' class.
        # expenses paramater: a dictionary where keys are expense categories and values are amounts.
        self.expenses = expenses

class Transactions:
    def __init__(self,date,amount,category):
        self.date = date
        self.amount = amount
        self.category = category 
    def __str__(self):
        return f'Transaction(date={self.date},amount={self.amount},category={self.category})'                                                                                                                                                                                                                                                                                                                                            
        
class Graph:
    def __init__(self,user_data):
        #initializes the 'Graphs' class.
        #user_data paramater: a dictionary that holds user data to then be used for plotting
        self.user_data = user_data
        
    #Meant to be implemented in subclasses like Barchart
    def plot(selt):
        raise NotImplementedError('subclasses must implement this method')

class Barchart(Graph):
    def plot(self):
        #creates a bar chart from user data.
        categories  = list(self.user_data.keys())
        values = list(self.user_data.values())

        plt.bar(categories, values, color = 'blue' , label = 'Expences')
        plt.title('User expences')
        plt.xlabel('categories')
        plt.ylabel('="Amount(£)')
        plt.show()

class Piechart(Graph):
    def plot(self):
        #creates a pie chart using user data.
        categories = list(self.user_data.keys())
        values = list(self.user_data.values())
        
        plt.pie(values,labels=categories,autopct= '%1.1f%%')#autopct= '%1.1f%% is used to display percentages
        plt.title('user expences visualisation')
        plt.show()

class Personalfinanceapp():
    def __init__(self,root,logged_in_user_id):
        #makes a connection with the 'user' database.
        self.userid = logged_in_user_id
        self.root = root
        self.root.title('Personal Finance Tracker ')
        self.conn = sqlite3.connect('user.db')
        self.cursor = self.conn.cursor()                                                                                                                                                                                                                                                    
        
        #initialises notebook
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand = True, fill = 'both')
                
        #adds the expenses tab
        self.expenses_tab = tk.Frame(self.notebook)
        self.notebook.add(self.expenses_tab,text = 'Expenses')
        #adds components to the expenses tab
        self.setup_expenses_tab()
       
        self.transactions_tab = tk.Frame(self.notebook)
        self.notebook.add(self.transactions_tab,text = 'Transactions')
        self.setup_transactions_tab()

        self.savings_tab = tk.Frame(self.notebook)
        self.notebook.add(self.savings_tab,text = 'Savings')
        self.setup_savings_tab()

        self.budget_tab = tk.Frame(self.notebook)
        self.notebook.add(self.budget_tab,text = 'Budget')
        self.setup_budget_tab()
    
    

    def setup_expenses_tab(self):

        #label and field for the expense category 
        self.category_label = tk.Label(self.expenses_tab, text= 'Expense Category')
        self.category_label.grid(row=0,column=0, padx=10,pady=10)
        self.category_entry = tk.Entry(self.expenses_tab)
        self.category_entry.grid(row=0,column=1,padx =10,pady=10)

        #label and field for the amount category
        self.amount_label = tk.Label(self.expenses_tab,text = 'Amount(£):')
        self.amount_label.grid(row=1, column=0, padx =10,pady=10)
        self.amount_entry = tk.Entry(self.expenses_tab)
        self.amount_entry.grid(row = 1, column=1, padx= 10, pady=10)

        #Button to add new expence
        self.add_button = tk.Button(self.expenses_tab, text="Add Expense", command=self.add_expense)
        self.add_button.grid(row = 2,column= 0,columnspan=2,pady=10)

        #Button to display charts
        self.plot_button = tk.Button(self.expenses_tab,text = 'Analyse data', command = self.plot_expenses)
        self.plot_button.grid(row=3, column=0,columnspan=2,pady=10)

               
    def add_expense(self):
            
        #Adds expenses to the dictionary 
        category = self.category_entry.get().strip()
        try:
            amount = float(self.amount_entry.get())
            if not category:
                messagebox.showerror('Invalid Input', 'You must complete all fields.')
            elif not category.isalpha():
                messagebox.showerror('Invalid Input','Category must only contain letters')
            elif amount <= 0:
                messagebox.showerror('Invalid Input', 'Amount must be greater than zero.')
            else:
                #Adding a new expense into the Expenses database                              
                self.cursor.execute('INSERT INTO expenses (E_userid,Category,Amount) VALUES (?,?,?)',(self.userid,category,amount))
                self.conn.commit()
                
                messagebox.showinfo('successfully',f'Added {category}: £{amount} for user {self.userid}')

                #clearing the fields for a new entry
                self.category_entry.delete(0,tk.END)
                self.amount_entry.delete(0,tk.END)

        except ValueError:
            #If the user inputs non numerical values
            messagebox.showerror('Invalid Input', 'Amount must be a number.')

    def plot_expenses(self):
        #Fetches the current users expenses from the Expenses table
        self.cursor.execute('SELECT Category,Amount From Expenses WHERE E_userid = ?', (self.userid,))
        self.conn.commit()
        user_data = self.cursor.fetchall()
        if not user_data:
            messagebox.showinfo('No data','No expenses found for this user')
            return
        #creates a list of categories and amounts    
        categories = [entry[0] for entry in user_data]
        amounts = [entry[1] for entry in user_data]

        plt.figure(figsize=(12,6))

        #bar chart
        plt.subplot(1,2,1)
        plt.bar(categories,amounts,color = 'darkturquoise')
        plt.title('user expenses - Bar chart')
        plt.xlabel('Categories')
        plt.ylabel('amounts(£)')

        #pie chart
        plt.subplot(1,2,2)
        plt.pie(amounts,labels = categories,autopct='%1.1f%%',startangle=140)
        plt.title('user expencses - pie chart ')                                                                                                                                                                                                                                    

        plt.tight_layout()
        plt.show()
    

    def setup_transactions_tab(self):
        #Label for the user to enter their date                                                                             
        self.date_label =tk.Label(self.transactions_tab, text='Date (DD-MM-YYYY)')
        self.date_label.grid(row=0,column=0,padx=10,pady=10)
        self.date_entry =tk.Entry(self.transactions_tab)
        self.date_entry.grid(row=0,column=1,padx=10,pady=10)
        #Label for the user to enter the category of the transaction
        self.transaction_category_label=tk.Label(self.transactions_tab,text='category:')
        self.transaction_category_label.grid(row=1,column=0,padx=10,pady=10)
        self.transactions_category_entry=tk.Entry(self.transactions_tab)
        self.transactions_category_entry.grid(row=1,column=1,padx=10,pady=10)
        #Label for the user to enter the amount 
        self.transactions_amount_label = tk.Label(self.transactions_tab,text = 'Amount(£):')
        self.transactions_amount_label.grid(row=2,column=0,padx=10,pady=10 )
        self.transactions_amount_entry = tk.Entry(self.transactions_tab)
        self.transactions_amount_entry.grid(row=2,column=1,padx=10,pady=10)
        # transactions button
        self.add_transaction_button = tk.Button(self.transactions_tab,text='Add Transaction',command=self.add_transaction)
        self.add_transaction_button.grid(row=3,column=0,columnspan=2,pady=10)
        #Analyse transactions button
        self.analyse_button = tk.Button(self.transactions_tab,text = 'Analyse',command=self.plot_transactions)
        self.analyse_button.grid(row=4,column=0,columnspan=2,pady=10)


    
    def add_transaction(self):
        try:
            # Get user inputs
            date = self.date_entry.get().strip()
            amount = int(self.transactions_amount_entry.get().strip())
            category = self.transactions_category_entry.get().strip()
            
            if not category.isalpha():
                messagebox.showerror('Invalid input','category must only contain letters')
                return            
            #Converts the string to date using d-m-y for users and y-m-d for the database
            formatted_date = datetime.datetime.strptime(date, '%d-%m-%Y').strftime('%Y-%m-%d')
            if formatted_date and category and amount > 0:
                self.cursor.execute('INSERT INTO Transactions (T_userid, Category, Amount, Date) VALUES (?, ?, ?, ?)',(self.userid, category, amount, formatted_date))
                self.conn.commit()
               
                # Convert date back to DD-MM-YYYY for display
                display_date = datetime.datetime.strptime(formatted_date, '%Y-%m-%d').strftime('%d-%m-%Y')
                messagebox.showinfo("Success", f"Transaction added:\nDate: {display_date}, Amount: {amount}, Category: {category} for user: {self.userid}")
                self.date_entry.delete(0, tk.END)
                self.transactions_amount_entry.delete(0, tk.END)
                self.transactions_category_entry.delete(0, tk.END)
            else:
                messagebox.showerror('Invalid Input', 'Please ensure all fields are filled and the amount is positive.')
        except ValueError:
            messagebox.showerror('Invalid Input', 'Ensure the date is in DD-MM-YYYY format and the amount is a number.')

    
    def plot_transactions(self):
        self.cursor.execute('SELECT Date,Amount FROM Transactions WHERE T_userid = ?',(self.userid,))
        
        transactions = self.cursor.fetchall()
        if not transactions:
            messagebox.showinfo('No Transactions','No transactions found for this user.')
            return
        sorted_transactions = sorted(transactions, key=lambda t:datetime.datetime.strptime(t[0],'%Y-%m-%d'))
            

        dates = [datetime.datetime.strptime(t[0],'%Y-%m-%d').strftime('%d-%m-%Y') for t in sorted_transactions]
        amounts = [t[1] for t in sorted_transactions]

        plt.figure(figsize=(8,4))
        plt.plot(dates,amounts,marker = 'o',linestyle = '-')
        plt.title('Transactions Over Time')
        plt.xlabel('Date')
        plt.ylabel('Amount(£)')
        plt.grid(True)
            
        plt.show()


    def setup_savings_tab(self):
        self.goal_label =tk.Label(self.savings_tab,text = 'New Saving Goal:')
        self.goal_label.grid(row =0,column=0,padx=5,pady=5)
        self.goal_entry = tk.Entry(self.savings_tab)
        self.goal_entry.grid(row=0,column=1,padx=5,pady=5)

        self.target_amount_label =tk.Label(self.savings_tab,text= 'Target Amount(£):')
        self.target_amount_label.grid(row=1,column =0,padx=5,pady=5)
        self.target_amount_entry = tk.Entry(self.savings_tab)
        self.target_amount_entry.grid(row=1,column=1,padx=5,pady=5)
        
        tk.Button(self.savings_tab,text='Create Saving',command =self.new_saving).grid(row=2,column=0,columnspan=2,pady=10)

        self.saving_var =tk.Label(self.savings_tab,text='Select Saving Goal:').grid(row=3,column=0,padx=5,pady=5)
        self.saving_var = tk.StringVar()
        self.saving_dropdown =ttk.Combobox(self.savings_tab,textvariable=self.saving_var,state='readonly')
        self.saving_dropdown.grid(row=3,column=1,padx=5,pady=5)
        self.load_savings()

        self.add_amount = tk.Label(self.savings_tab,text='Add Amount(£):')
        self.add_amount.grid(row=4,column=0,padx=5,pady=5)
        self.add_amount_entry = tk.Entry(self.savings_tab)
        self.add_amount_entry.grid(row=4,column=1,padx=5,pady=5)

        tk.Button(self.savings_tab,text='Add to Saving',command = self.add_to_saving).grid(row=5,column=0,columnspan=2,pady=10)
        tk.Button(self.savings_tab,text='Show Progress',command = self.show_progress).grid(row =6 ,column=0,columnspan=2,pady=10)
        
        self.progress_bar = ttk.Progressbar(self.savings_tab,orient='horizontal',length=200,mode='determinate')
        self.progress_bar.grid(row =7,column=0,columnspan=2,pady=5)

        self.progress_label =tk.Label(self.savings_tab,text='0%')
        self.progress_label.grid(row=8,column=0,columnspan=2,pady =5)


    def load_savings(self):
        self.cursor.execute('SELECT savingid,goal FROM Savings WHERE S_userid=?',(self.userid,))
        savings = self.cursor.fetchall()
        self.saving_dropdown['values'] = [f'{s[0]} - {s[1]}'for s in savings]
    
    def show_progress(self):
        selected_saving = self.saving_var.get()
        if not selected_saving:
            messagebox.showerror('Error','Please select a saving goal first.')
            return
        
        saving_id = selected_saving.split(" - ")[0]  
        self.cursor.execute("SELECT amount, target_amount FROM Savings WHERE savingid=?", (saving_id,))
        result = self.cursor.fetchone()

        if result:
            amount_saved, target_amount = result
            if target_amount > 0:
                progress = (amount_saved/target_amount)*100
                self.progress_bar['value']=progress
                self.progress_label.config(text=f'{progress:.2f}%')
            else:
                messagebox.showerror('Error','No target set for this goal.')
        else:
            messagebox('error','savings goal not found')
    
    def new_saving(self):
        goal = self.goal_entry.get()
        if not goal.isalpha():
            messagebox.showerror('Invalid input','Goal must be in letters')
            return 
        try:
            target_amount = float(self.target_amount_entry.get())
            if target_amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive target amount.")
            return

        if goal:
            self.cursor.execute("INSERT INTO Savings (s_userid, goal, target_amount,amount) VALUES (?, ? , ? ,?)", 
                                (self.userid, goal, target_amount,0))
            self.conn.commit()
            messagebox.showinfo("Success", "New savings goal added.")
            self.load_savings()
            self.goal_entry.delete(0, tk.END)
            self.target_amount_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Goal name cannot be empty.")
        
    def add_to_saving(self):
        
        selected_saving = self.saving_var.get()
        try:
            amount_to_add = float(self.add_amount_entry.get())
            if amount_to_add <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive amount.")
            return

        if selected_saving:
            saving_id = selected_saving.split(" - ")[0]  # Extract saving ID
            self.cursor.execute("UPDATE Savings SET amount = amount + ? WHERE savingid=?", (amount_to_add, saving_id))
            self.conn.commit()
            messagebox.showinfo("Success", "Amount added to savings.")
            self.add_amount_entry.delete(0, tk.END)
            self.load_savings()
        else:
            messagebox.showerror("Error", "Select a goal before adding.")

    def setup_budget_tab(self):
        self.budget_category_label = tk.Label(self.budget_tab, text="Enter New Budget Category:")
        self.budget_category_label.pack(pady=5)
        self.budget_category_entry = tk.Entry(self.budget_tab)
        self.budget_category_entry.pack(pady=5)
        
        self.budget_limit_label = tk.Label(self.budget_tab, text="Enter Budget Limit Amount:")
        self.budget_limit_label.pack(pady=5)
        self.budget_limit_entry = tk.Entry(self.budget_tab)
        self.budget_limit_entry.pack(pady=5)

        self.budget_date_label = tk.Label(self.budget_tab, text="Enter Budget Date (DD-MM-YYYY):")
        self.budget_date_label.pack(pady=5)
        self.budget_date_entry = tk.Entry(self.budget_tab)
        self.budget_date_entry.pack(pady=5)

        self.set_budget_button = tk.Button(self.budget_tab, text="Set Budget", command=self.set_budget)
        self.set_budget_button.pack(pady=5)
        
        self.check_budget_label = tk.Label(self.budget_tab, text="Select Category to Check Budget:")
        self.check_budget_label.pack(pady=5)
      
        self.budget_category_combobox = ttk.Combobox(self.budget_tab, state="readonly")
        self.budget_category_combobox.pack(pady=5)
        self.check_budget_button = tk.Button(self.budget_tab, text="Check Budget Status", command=self.check_budget_status)
        self.check_budget_button.pack(pady=5)

        self.budget_status_label = tk.Label(self.budget_tab, text="")
        self.budget_status_label.pack(pady=5)       
        self.populate_categories()       
        
    def populate_categories(self):
        # Fetch categories from database and populate combobox
        self.cursor.execute("SELECT DISTINCT Category FROM Budget WHERE B_userid=?", (self.userid,))
        categories = [row[0] for row in self.cursor.fetchall()]
        self.budget_category_combobox['values'] = categories

    def set_budget(self):
        category = self.budget_category_entry.get().strip()  
        budget_limit = self.budget_limit_entry.get().strip()
        date = self.budget_date_entry.get().strip()

        # Check if the inputs are valid
        if not category or not date or not budget_limit:
            messagebox.showerror('Invalid Input', 'Please ensure all fields are filled correctly.')
            return 
        elif not category.isalpha():
            messagebox.showerror('Invalid input','Categoty must be in letters')
            return
        try:
            budget_limit = float(budget_limit)
            formatted_date = datetime.datetime.strptime(date, '%d-%m-%Y').strftime('%Y-%m-%d')
        except ValueError:
            messagebox.showerror('Invalid Input', 'you must enter a valid budget,amount and date to proceed.')
            return

        # Insert the budget into the database
        self.cursor.execute('INSERT INTO Budget (B_userid, Category, "Limit", Amount, Date)VALUES (?, ?, ?, ?, ?)', 
                            (self.userid, category, budget_limit, 0.0, formatted_date))
        self.conn.commit()
        messagebox.showinfo('Success', f'Budget set for {category} with a limit of {budget_limit} on {formatted_date}.')
        self.budget_category_entry.delete(0, tk.END)
        self.budget_limit_entry.delete(0, tk.END)
        self.budget_date_entry.delete(0,tk.END)
        

    def check_budget_status(self):      
        category = self.budget_category_combobox.get().strip()
        if not category:
            messagebox.showerror('Invalid Input', 'Please select a budget category to check.')
            return
                
        # Fetch the latest budget for the selected category (most recent entry)
        self.cursor.execute("SELECT [Limit], [Date] FROM Budget WHERE B_userid = ? AND Category = ? ORDER BY Date DESC LIMIT 1",(self.userid, category))
        budget_data = self.cursor.fetchone()
        if not budget_data:
            self.budget_status_label.config(text=f"No budget found for {category}.", fg="orange")
            return
        budget_limit, budget_date = budget_data
        # Check transactions up to the budget date
        self.cursor.execute("SELECT SUM(Amount) FROM Transactions WHERE T_userid = ? AND Category = ? AND Date <= ?",(self.userid, category, budget_date))
        total_spent = self.cursor.fetchone()[0] or 0  
       # Compare budget with spending
        if total_spent > budget_limit:
            self.budget_status_label.config(text=f"Budget exceeded! (£{total_spent} spent, limit: £{budget_limit})", fg="red")
        else:
            remaining = budget_limit - total_spent
            self.budget_status_label.config(text=f"On track! (£{total_spent} spent, £{remaining} remaining)", fg="green")

    
    def __del__(self):
        if hasattr(self, 'conn') and self.conn:
            self.conn.close()

        
#main program execution.
if __name__ == '__main__':
    root = tk.Tk()
    app = Personalfinanceapp(root,logged_in_user_id)    
    root.mainloop()            