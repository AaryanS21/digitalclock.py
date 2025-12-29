from tkinter import*
from tkinter.ttk import*
import random
from time import strftime

win = Tk()
win.title('Digital Clock')
win.geometry('800x200')

def time():
    string = strftime('%H:%M:%S %p %B %A')
    lbl.config(text=string)
    lbl.after(1000,time)

#%b for short month name and %B for full month name
#%a for short day name and %A for full day name





colors = ['Blue','Red','Green','Purple','black']

lbl = Label(win,font=('calibri',90,'bold'),background=random.choice(colors),foreground='White')
lbl.pack(anchor='center')

time()









win.mainloop()