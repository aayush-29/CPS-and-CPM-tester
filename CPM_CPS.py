import tkinter as tk
import time

print("="*30)
print("         CPM and CPS Tester")
print("="*30)

mode=input("Enter whether you want to test CPM or CPS: ").strip().lower()
if mode=="cpm":
    label_text="Click per minute"
    duration=60
else:
    label_text="Click per second"
    duration=5
    
label_text="Click per second"
count=0
timer=False
remaining=duration

root=tk.Tk()
root.title("Tester")
root.geometry("300x300")

timer_label = tk.Label(root, text=f"Time left: {duration}s", font=("Arial", 11))
timer_label.pack(pady=5)

info_label = tk.Label(root, text=f"Test duration: {duration}s\nClick the button to start!", font=("Arial", 11))
info_label.pack(pady=10)

count_label = tk.Label(root, text="Clicks: 0", font=("Arial", 14, "bold"))
count_label.pack(pady=5)

def update_timer():
    global remaining
    if remaining > 0:
        remaining -= 1
        timer_label.config(text=f"Time left: {remaining}s")
        root.after(1000, update_timer)
    else:
        finish_test()

def finish_test():
    button.config(state="disabled")
    if mode == "cpm":
        result = count 
    else:
        result = count / duration 
    info_label.config(text=f"Test Over!\n{label_text}: {result:.2f}")

def on_click():
    global count, timer
    if remaining <= 0:
        return  # test already finished, ignore clicks
    count += 1
    count_label.config(text=f"Clicks:{count}")
    if not timer:
        timer = True
        info_label.config(text="Test running...")
        root.after(1000, update_timer)

button = tk.Button(root, text="CLICK ME", font=("Arial", 12, "bold"),
                    fg="black", bg="white", command=on_click)
button.pack(pady=20)

root.mainloop()



