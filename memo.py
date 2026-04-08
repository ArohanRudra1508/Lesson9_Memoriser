from tkinter import *
from tkinter.filedialog import *
from tkinter import messagebox

win = Tk()
win.title("Memoriser")
win.configure(bg = "pink")
win.geometry("700x400")


def open_file():
    fin = askopenfile(title = "Open File")
    if fin is not None:
        con = messagebox.askyesorno("Confirm", "Do you want to delete the existing list items before proceeding?")
        if con:
            listbox.delete(0, END)
        items = fin.readlines()
        for item in items:
            listbox.insert(END, item.strip())

def save_file():
    fout = asksaveasfile(defaultextension = ".txd")
    if fout is not None:
        for item in listbox.get(0, END):
            print(item.strip(), file = fout)
        listbox.delete(0, END)

def add_item():
    tak = ent.get()
    listbox.insert(END, tak)
    ent.delete(0, END)

def delete_file():
    index = listbox.curselection()
    if index:
        listbox.delete(index)

open1 = Button(win, text = "OPEN", width = 15, command = open_file)
open1.grid(row = 0, column = 1, padx = 10, pady = 10)

delete = Button(win, text = "DELETE", width = 15, command = delete_file)
delete.grid(row = 0, column = 2, padx = 10, pady = 10)

save = Button(win, text = "SAVE", width = 15, command = save_file)
save.grid(row = 0, column = 3, padx = 10, pady = 10)

ent = Entry(win, width = 35)
ent.grid(row = 1, column = 1, columnspan = 2)

add = Button(win, text = "ADD", width = 15, command = add_item)
add.grid(row = 1, column = 3, padx = 10, pady = 10)

fra = Frame(win)

scr = Scrollbar(fra, orient = "vertical")
scr.pack(side = RIGHT, fill = Y)

lis = Listbox(fra, width = 70, yscrollcommand = scr.set, bg = "red")
lis.pack(side = LEFT)

fra.grid(row = 2, column = 0, columnspan = 4)

win.mainloop()

