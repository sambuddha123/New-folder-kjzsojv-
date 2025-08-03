from tkinter import *
from datetime import date
root= Tk()
root.title("hi")
root.geometry("400x400")
root.config(bg="lightblue")
root.mainloop()

l1= Label( text="hi", bg="white",height=2, width=10)
l2= Label( text="hello", bg="black", height=2, width=10)
e1=Entry()

def display():
    name= e1.get()
    global Message
    Message="hi welcome "
    great= "hi " + name
    text_box.insert(END,great)
    text_box.insert(END, Message)
    text_box.insert(END, date.today())
text_box= Text( height=10)
b1= Button( text="submit", command=display, bg="green", fg="gray",height=2)
l1.pack()
l2.pack()
e1.pack()
b1.pack()
text_box.pack()
root.mainloop()