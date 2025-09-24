import tkinter as tk
from time import strftime
import random
def r2h(r,g,b):
    return f"#{r:02x}{g:02x}{b:02x}"

def esc(event=None):
    root.destroy()

root = tk.Tk()
root.title("Clock")
root.attributes('-fullscreen', True)
root.configure(bg="black")
last_minute = None
def time():
    global last_minute
    current_time = strftime('%I:%M:%S %p')
    current_date = strftime('%A, %B %d, %Y') 
    lbl_time.config(text=current_time)
    lbl_date.config(text=current_date)
    
    current_minute = strftime('%M')
    if current_minute != last_minute:
        last_minute = current_minute
        l=[]
        for i in range(3):
            x=random.randint(0,255)
            l.append(x)
        print(l)
        rr=r2h(l[0],l[1],l[2])
        lbl_time.config( fg=rr,bg="black")
        lbl_date.config( fg=rr,bg="black")
    root.after(1000, time)
lbl_time = tk.Label(root, font=('Comic Sans MS', 150), fg='light green' )
lbl_time.pack(padx=50, pady=(150,10))
lbl_date = tk.Label(root, font=('Comic Sans MS', 50), fg='light green' )
lbl_date.pack(padx=50, pady=(0,150))
root.bind('<Escape>', esc)
time()
root.mainloop()
