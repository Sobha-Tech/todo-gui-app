import tkinter as tk

tasks = []

def add_task():
    task = entry.get()
    if task != "":
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)
        tasks.pop(selected[0])

def mark_done():
    selected = listbox.curselection()
    if selected:
        task = listbox.get(selected)
        listbox.delete(selected)
        listbox.insert(selected, "✅ " + task)

# Window
window = tk.Tk()
window.title("To-Do List App")
window.geometry("300x400")

# Input box
entry = tk.Entry(window, width=25)
entry.pack(pady=10)

# Buttons
add_btn = tk.Button(window, text="Add Task", command=add_task)
add_btn.pack()

delete_btn = tk.Button(window, text="Delete Task", command=delete_task)
delete_btn.pack()

done_btn = tk.Button(window, text="Mark Done", command=mark_done)
done_btn.pack()

# List box
listbox = tk.Listbox(window, width=40, height=15)
listbox.pack(pady=10)

# Run app
window.mainloop()