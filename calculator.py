import tkinter as tk
from math import sin, cos, tan, radians, factorial, log, log10, e, sqrt, pi

# -------------------- History --------------------
history_list = []

# -------------------- Colors --------------------
BG_COLOR = "#000000" 
DISPLAY_BG = "#2a2a3a"
BTN_COLOR = "#292946"
OP_COLOR = "#8f5fe8"
FUNC_COLOR = "#a57ee8"
TEXT_COLOR = "#ffffff"
HOVER_COLOR = "#3e3e5e"
PRESS_COLOR = "#ffb347"

normal_mode = True  # Default: Normal mode
history_visible = True

# -------------------- Functions --------------------
def toggle_mode():
    global normal_mode
    normal_mode = not normal_mode
    if normal_mode:
        sci_frame.pack_forget()
    else:
        sci_frame.pack(expand=True, fill="both", pady=3)

def toggle_history():
    global history_visible
    history_visible = not history_visible
    if history_visible:
        history_frame.pack(side="right", fill="y", padx=5, pady=5)
        update_history()
    else:
        history_frame.pack_forget()

def sin_deg(x): return sin(radians(x))
def cos_deg(x): return cos(radians(x))
def tan_deg(x): return tan(radians(x))

def click(value):
    current = entry_var.get()
    try:
        if value == "=":
            expr = current.replace("√","sqrt").replace("x!","factorial")
            expr = expr.replace("sin","sin_deg").replace("cos","cos_deg").replace("tan","tan_deg")
            expr = expr.replace("ln","log").replace("log","log10")
            expr = expr.replace("^2","**2").replace("^3","**3").replace("^","**")
            expr = expr.replace("10^x","10**").replace("exp","e**").replace("1/x","1/(")
            result = str(eval(expr))
            entry_var.set(result)
            history_list.append(f"{current} = {result}")
            if history_visible: update_history()
        elif value=="AC":
            entry_var.set("")
        elif value=="←":
            entry_var.set(current[:-1])
        elif value in ["sin","cos","tan","ln","log","exp"]:
            entry_var.set(current+value+"(")
        elif value in ["^2","^3","10^x","1/x","√","^","x!","π","e"]:
            entry_var.set(current+value)
        else:
            entry_var.set(current+value)
    except:
        entry_var.set("Error")

def key_press(event):
    if event.char.isdigit() or event.char in "+-*/.%()":
        entry_var.set(entry_var.get()+event.char)
    elif event.keysym=="Return": click("=")
    elif event.keysym=="BackSpace": entry_var.set(entry_var.get()[:-1])
    elif event.keysym.lower()=="c": entry_var.set("")

def update_history():
    history_text = "\n".join(history_list[-20:][::-1])
    history_var.set(history_text)

def on_enter(e): e.widget['bg']=HOVER_COLOR
def on_leave(e):
    t = e.widget.cget("text")
    if t in ["+","-","*","/","=","%","←","AC"]:
        e.widget['bg'] = OP_COLOR
    elif t in ["sin","cos","tan","ln","log","x!","π","e","^2","^3","10^x","exp","1/x","√","^"]:
        e.widget['bg'] = FUNC_COLOR
    else:
        e.widget['bg'] = BTN_COLOR
def on_press(e): e.widget['bg']=PRESS_COLOR
def on_release(e): on_leave(e)

# -------------------- Window --------------------
root = tk.Tk()
root.title("Normal + Scientific Calculator")
root.geometry("900x700")
root.config(bg=BG_COLOR)

entry_var = tk.StringVar()
history_var = tk.StringVar()

# -------------------- Display --------------------
entry_frame = tk.Frame(root, bd=0, bg=DISPLAY_BG)
entry_frame.pack(fill="both", padx=10, pady=10)
entry = tk.Entry(entry_frame,textvar=entry_var,font=("Arial",28),bd=0,bg=DISPLAY_BG,fg=TEXT_COLOR,justify="right")
entry.pack(fill="both", ipadx=8, ipady=25)
entry.focus_set()

# -------------------- Top Buttons --------------------
top_btn_frame = tk.Frame(root, bg=BG_COLOR)
top_btn_frame.place(x=10, y=10)
mode_button = tk.Button(top_btn_frame,text="⮌",font=("Arial",16),bg=FUNC_COLOR,fg=TEXT_COLOR,command=toggle_mode)
mode_button.pack(side="left", padx=5)
history_button = tk.Button(top_btn_frame,text="H",font=("Arial",16),bg=FUNC_COLOR,fg=TEXT_COLOR,command=toggle_history)
history_button.pack(side="left", padx=5)

# -------------------- Main Layout --------------------
main_frame = tk.Frame(root, bg=BG_COLOR)
main_frame.pack(expand=True, fill="both")
calc_frame = tk.Frame(main_frame, bg=BG_COLOR)
calc_frame.pack(side="left", expand=True, fill="both")

# -------------------- History Frame --------------------
history_frame = tk.Frame(main_frame, bg="#222222", width=250)
history_frame.pack(side="right", fill="y", padx=5, pady=5)
history_label = tk.Label(history_frame, textvariable=history_var, font=("Arial",14), justify="left", bg="#222222", fg="#ffffff", anchor="nw")
history_label.pack(fill="both", padx=5, pady=5)

# -------------------- Normal Buttons --------------------
norm_frame = tk.Frame(calc_frame,bg=BG_COLOR)
norm_buttons = [
    ["AC","←","%","/","=",],
    ["7","8","9","*",],
    ["4","5","6","-",],
    ["1","2","3","+",],
    ["(",")","0",".",]
]
for row in norm_buttons:
    f = tk.Frame(norm_frame,bg=BG_COLOR)
    f.pack(expand=True, fill="both", pady=2)
    for b in row:
        color=OP_COLOR if b in ["+","-","*","/","=","←","AC"] else BTN_COLOR
        btn=tk.Button(f,text=b,font=("Arial",20),bg=color,fg=TEXT_COLOR,bd=0,relief="raised",highlightthickness=0,command=lambda x=b: click(x))
        btn.pack(side="left",expand=True,fill="both",padx=4,pady=4)
        btn.bind("<Enter>",on_enter); btn.bind("<Leave>",on_leave)
        btn.bind("<ButtonPress-1>",on_press); btn.bind("<ButtonRelease-1>",on_release)
norm_frame.pack(expand=True, fill="both", pady=3, side="top")

# -------------------- Scientific Buttons Simplified --------------------
sci_frame = tk.Frame(calc_frame,bg=BG_COLOR)
sci_buttons = [
    ["sin", "cos", "tan", "ln", "log"],
    ["√", "^2", "^3", "^", "10^x"],
    ["x!", "π", "e", "exp", "1/x"]
]
for row in sci_buttons:
    f=tk.Frame(sci_frame,bg=BG_COLOR)
    f.pack(expand=True, fill="both", pady=2)
    for b in row:
        btn=tk.Button(f,text=b,font=("Arial",18),bg=FUNC_COLOR,fg=TEXT_COLOR,bd=0,relief="raised",highlightthickness=0,command=lambda x=b: click(x))
        btn.pack(side="left",expand=True,fill="both",padx=4,pady=4)
        btn.bind("<Enter>",on_enter); btn.bind("<Leave>",on_leave)
        btn.bind("<ButtonPress-1>",on_press); btn.bind("<ButtonRelease-1>",on_release)
# Initially hidden
sci_frame.pack_forget()

# -------------------- Keyboard Input --------------------
root.bind("<Key>", key_press)

root.mainloop()
