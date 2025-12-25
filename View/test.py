import tkinter as tk

app = tk.Tk()
text = '0'
app.geometry('300x300')

def delitter(string):
    rezult = list(string)
    del rezult[-1]
    return ''.join(rezult)

def chencher(event):
    f = e_1.get()
    p = event.char
    geng = str(f) + str(p)
    try:
        exit = int(geng)
    except:
        try:
            geng = e_1.get()
            exit = int(delitter(geng))
        except:
            exit = 0
    rezult = exit * 2
    lbl.configure(text=rezult)

e_1 = tk.Entry(app)
e_1.pack()
lbl = tk.Label(app, text=text)
lbl.pack()

for i in range(48, 58):
    e_1.bind(chr(i), chencher)

e_1.bind('<BackSpace>', chencher)

app.mainloop()
