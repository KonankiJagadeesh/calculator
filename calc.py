import tkinter as tk
import math
import tkinter as tk

def press(v):
    entry.insert(tk.END,v)

def clear():
    entry.delete(0,tk.END)
def cal():
    try:
        expr = entry.get()
        def sin(x): return math.sin(math.radians(x))
        def cos(x): return math.cos(math.radians(x))
        def tan(x): return math.tan(math.radians(x))
        def cot(x): return 1 / math.tan(math.radians(x))
        def sqrt(x): return (math.sqrt(x))



        allowed = {
            "sin": sin,
            "cos": cos,
            "tan": tan,
            "cot": cot,
            "pi": math.pi,
            "sqrt": sqrt
        }

        result = eval(expr, {"__builtins__": None}, allowed)
        entry.delete(0, tk.END)
        entry.insert(0, result)

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "ERROR")

root= tk.Tk()
root.title("Calsi")
root.configure(bg="#1e1e1e")
root.resizable(False,False)
entry=tk.Entry(root,font=("Arial",20),bg="#2d2d2d",fg="white",bd=1,justify="right")
entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
buttons=[
     'sin','cos','tan','cot',
     'pi','sqrt','(',')',
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]
r=1
c=0
for b in buttons:
    cmd=cal if b=='=' else lambda x=b:press(x)
    tk.Button(root,text=b,command=cmd,font=("Segoe UI",14),width=5,height=2,bg="#ff9500" if b in "+-*/="else"#3a3a3a",fg="white",bd=0).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    if c==4:
        c=0
        r+=1
tk.Button(root,text="C",command=clear,font=("Segoe UI",21),width=22,height=2,bd=0,fg="white",bg="#3c00ff").grid(row=r,column=c, columnspan=4, pady=8)
    

root.mainloop()
