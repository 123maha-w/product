from tkinter import * 

root = Tk()
root.title('getting started with widgets')
root.geometry('400x300')

lbl = Label(text = "hey there!", fg="white",bg="#072f5f",width=300,height=1)

Name_lbl = Label(text="type number which you want to multiply in the textbox",bg="#3895d3")
Name_entry = Entry()

def display():
    
    name = Name_entry.get()

    global Message
    Message="type a number in the textbox"
    greet = "ans of "+name+"\nis.."

    Text_box.insert(END,greet)
    Text_box.insert(END,Message)
    Text_box.insert(END,)

Text_box = Text(height=3)




btn = Button(text="enter ans", command = display, height=1,bg="#1261a0",fg="white")

lbl.pack()
Name_lbl.pack()
Name_entry.pack()
btn.pack()
Text_box.pack()

root.mainloop()