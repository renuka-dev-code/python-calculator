import tkinter as tk
window=tk.Tk()
window.title("calculator")
window.geometry("300x400")
display=tk.Entry(window,width=30)
display.grid(row=0,column=0,columnspan=3,padx=10,pady=20)
def press(value):
    display.insert(tk.END,value)
def calculator():
    try:
        expression=display.get().replace("%","/100")
        result=eval(expression)
        display.delete(0,tk.END)
        display.insert(0,result)
    except:
        display.delete(0,tk.END)
        display.insert(0,"error")
    def clear():
        display.delete(0,tk.END)
    
button7=tk.Button(window,text="7",width=5,height=2,
                  command=lambda:
                  press("7"))
button7.grid(row=1,column=0,padx=5,pady=5)
button8=tk.Button(window,text="8",width=5,height=2,command=lambda:
                  press("8"))
button8.grid(row=1,column=1,padx=5,pady=5)
button9=tk.Button(window,text="9",width=5,height=2,command=lambda:
                  press("9"))
button9.grid(row=1,column=2,padx=5,pady=5)
button6=tk.Button(window,text="6",width=5,height=2,command=lambda:
                  press("6"))
button6.grid(row=2,column=0,padx=5,pady=5)
button5=tk.Button(window,text="5",width=5,height=2,command=lambda:
                  press("5"))
button5.grid(row=2,column=1,padx=5,pady=5)
button4=tk.Button(window,text="4",width=5,height=2,command=lambda:
                  press("4"))
button4.grid(row=2,column=2,padx=5,pady=5)
button3=tk.Button(window,text="3",width=5,height=2,command=lambda:
                  press("3"))
button3.grid(row=3,column=0,padx=5,pady=5)
button2=tk.Button(window,text="2",width=5,height=2,command=lambda:
                  press("2"))
button2.grid(row=3,column=1,padx=5,pady=5)
button1=tk.Button(window,text="1",width=5,height=2,command=lambda:
                  press("1"))
button1.grid(row=3,column=2,padx=5,pady=5)
divide=tk.Button(window,text="/",width=5,height=2,
                 command=lambda:
                                press("/"))
buttonpercent=tk.Button(window,text="%",width=5,
                        height=2,command=lambda:press("%"))
buttonpercent.grid(row=4,column=0,padx=5,pady=5)
button_dot=tk.Button(window,text=".",width=5,height=2,
                     command=lambda:press("."))
button_dot.grid(row=4,column=1,padx=5,pady=5)
divide.grid(row=1,column=3,padx=5,pady=5)
multiply=tk.Button(window,text="*",width=5,height=2,
                   command=lambda:
                                  press("*"))
multiply.grid(row=2,column=3,padx=5,pady=5)
minus=tk.Button(window,text="-",width=5,height=2,
                command=lambda:
                               press("-"))
minus.grid(row=3,column=3,padx=5,pady=5)
plus=tk.Button(window,text="+",width=5,height=2,
               command=lambda:
               press("+"))
plus.grid(row=3,column=3,padx=5,pady=5)
def clear():
    display.delete(0,tk.END)
clear=tk.Button(window,text="C",width=5,height=2,command=clear)
clear.grid(row=4,column=2,padx=5,pady=5)
equal=tk.Button(window,text="=",width=5,height=2,
                command=calculator)
equal.grid(row=4,column=3,padx=5,pady=5)
window.mainloop()


