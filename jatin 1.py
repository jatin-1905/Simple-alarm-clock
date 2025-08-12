
import tkinter as tk
from tkinter import messagebox
import time
import threading
from datetime import datetime

def check_alarm(alarm_time_str, sound_path=None):
    while True:
        now = datetime.now().strftime("%H:%M:%S")
        if now == alarm_time_str:
            # show popup (runs in main thread via after)
            root.after(0, lambda: messagebox.showinfo("Alarm", f"Alarm: {alarm_time_str}"))
            
            
            try:
                print('\a')
            except:
                pass
            break
        time.sleep(0.5)

def set_alarm():
    h = hour_var.get().zfill(2)
    m = minute_var.get().zfill(2)
    s = second_var.get().zfill(2)
    alarm = f"{h}:{m}:{s}"
    status_label.config(text=f"Alarm set for {alarm}")
    
    t = threading.Thread(target=check_alarm, args=(alarm,), daemon=True)
    t.start()

def update_clock():
    now = time.strftime("%H:%M:%S")
    time_label.config(text=now)
    root.after(200, update_clock)

root = tk.Tk()
root.title("Simple Alarm Clock")

time_label = tk.Label(root, font=("Helvetica", 48))
time_label.pack(pady=10)

frm = tk.Frame(root)
frm.pack(pady=5)

hour_var = tk.StringVar(value="00")
minute_var = tk.StringVar(value="00")
second_var = tk.StringVar(value="00")

tk.Entry(frm, width=3, textvariable=hour_var).grid(row=0, column=0)
tk.Label(frm, text=":").grid(row=0, column=1)
tk.Entry(frm, width=3, textvariable=minute_var).grid(row=0, column=2)
tk.Label(frm, text=":").grid(row=0, column=3)
tk.Entry(frm, width=3, textvariable=second_var).grid(row=0, column=4)

tk.Button(root, text="Set Alarm", command=set_alarm).pack(pady=10)
status_label = tk.Label(root, text="No alarm set")
status_label.pack()

update_clock()
root.mainloop()