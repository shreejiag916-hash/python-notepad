import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.title("My Notepad")
root.geometry("600x400")

text = tk.Text(root, wrap="word", undo=True)
text.pack(fill="both", expand=True)
current_file = None

def save_as():
    global current_file
    path = filedialog.asksaveasfilename(defaultextension=".txt",
                                        filetypes=[("Text files", "*.txt")])
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text.get("1.0", "end-1c"))
        current_file = path
        root.title(path)
def save_file():
    if current_file:
        with open(current_file, "w", encoding="utf-8") as f:
            f.write(text.get("1.0", "end-1c"))
    else:
        save_as()

def open_file():
    global current_file
    path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
    if path:
        with open(path, "r", encoding="utf-8") as f:
            text.delete("1.0", tk.END)
            text.insert("1.0", f.read())
        current_file = path
        root.title(path)

def new_file():
    global current_file
    text.delete("1.0", tk.END)
    current_file = None
    root.title("My Notepad")

menu = tk.Menu(root)
file_menu = tk.Menu(menu, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Save As", command=save_as)
menu.add_cascade(label="File", menu=file_menu)
root.config(menu=menu)

root.mainloop()