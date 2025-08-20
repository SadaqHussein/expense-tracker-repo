import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def create_matplotlib_graphs(root):
    # Create a figure for the line graph
    fig1 = Figure(figsize=(4, 3), dpi=100)
    ax1 = fig1.add_subplot(111)
    ax1.plot([1, 2, 3, 4, 5], [10, 20, 15, 25, 30], marker='o', linestyle='-', color='b')
    ax1.set_title("Line Graph")
    ax1.set_xlabel("X-axis")
    ax1.set_ylabel("Y-axis")
    
    # Create a figure for the bar chart
    fig2 = Figure(figsize=(4, 3), dpi=100)
    ax2 = fig2.add_subplot(111)
    ax2.bar(['A', 'B', 'C', 'D'], [3, 7, 1, 8], color='g')
    ax2.set_title("Bar Chart")
    
    # Create a figure for the pie chart
    fig3 = Figure(figsize=(4, 3), dpi=100)
    ax3 = fig3.add_subplot(111)
    ax3.pie([30, 20, 50], labels=['Category A', 'Category B', 'Category C'], autopct='%1.1f%%', colors=['red', 'blue', 'yellow'])
    ax3.set_title("Pie Chart")
    
    # Create canvas and place figures in the window
    canvas1 = FigureCanvasTkAgg(fig1, master=root)
    canvas1.get_tk_widget().grid(row=0, column=0, padx=10, pady=10)
    
    canvas2 = FigureCanvasTkAgg(fig2, master=root)
    canvas2.get_tk_widget().grid(row=0, column=1, padx=10, pady=10)
    
    canvas3 = FigureCanvasTkAgg(fig3, master=root)
    canvas3.get_tk_widget().grid(row=1, column=0, columnspan=2, padx=10, pady=10)

def main():
    root = tk.Tk()
    root.title("Matplotlib Graphs in Tkinter")
    
    create_matplotlib_graphs(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()
