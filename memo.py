from tkinter import *
from tkinter.filedialog import *

win = Tk()
win.title("Memoriser")

open1 = Button(win, text = "OPEN", width = 15)
open1.grid(row = 0, column = 0)

delete = Button(win, text = "DELETE", width = 15)
delete.grid(row = 0, column = 1)

save = Button(win, text = "SAVE", width = 15)
save.grid(row = 0, column = 2)

ent = Entry(win, width = 35)
ent.grid(row = 1, column = 0, columnspan = 2)

add = Button(win, text = "ADD", width = 15)
add.grid(row = 1, column = 2)

win.mainloop()

