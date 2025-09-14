import tkinter as tk

window = tk.Tk()
window.title('Label, Button & Entry Widget')
window.geometry('500x500')

nameLabel = tk.Label(window, text = 'Enter your name', bg = 'black', fg = 'white', 
                     width = 30, height = 2, 
                     font = ('Calibri', 30), bd = 5, relief = tk.SOLID) # RAISED, GROOVE, SOLID, RIDGE, SUNKEN
nameLabel.pack()

nameEntry = tk.Entry(window, bg = 'red', fg = 'white', font = ('Calibri, 30'), bd = 5, relief = tk.GROOVE)
nameEntry.pack(pady = 10)

submitButton = tk.Button(window, text = 'Submit', bg = 'blue', fg = 'white', 
                       width = 30,
                       font = ('Calibri', 30), bd = 5, relief = tk.RIDGE)
submitButton.pack()

window.mainloop()
