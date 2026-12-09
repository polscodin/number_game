from tkinter import *
import tkinter.font as font

window = Tk()
window.title("the number game")
window.geometry("400x400")

welcome_label = Label(window,text="welcome to the guessing game",font=font.Font(size=12))
welcome_label.pack()

name_question_label = Label(window,text="what is your name?",font=("Arial",15,"bold"))
name_question_label.place(x=50,y=100)

name_question_answer = Text(window,width=20,height=1)
name_question_answer.place(x=50,y=125)
window.mainloop()