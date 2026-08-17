from tkinter import*
from datetime import datetime

win = Tk()
win.title("flag time")


def time():
    time_live = datetime.now().strftime("%H:%M:%S")
    lable2.config(text=time_live)
    lable2.after(1000 ,time)


lable = Label(
    font="50",
    background="orange"
)
lable.place(x=10,y=10, height=100, width=400)


lable2 = Label(
    font=("calibri", 30, "bold" ),
    background="white",
    foreground="blue",

)
lable2.place(x=10,y=110, height=100, width=400)


lable3 = Label(
    font="50",
    background="green"
)
lable3.place(x=10,y=210, height=100, width=400)

time()

win.mainloop()