from tkinter import *
from tkinter import messagebox
window = Tk()
window.geometry('200x200')

def msg():
    messagebox.showwarning('Alert by Savda', 'WARNING! VIRUS ALERT!')

btn = Button(window, text='scan for virus', fg='black', bg='blue', command=msg )
btn.place(x=40, y=80)

window.mainloop()
