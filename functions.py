#tkinter functions
#tk.Label - shows text on screen
#tk.Button - creates a button (requires a function to do something  tho)
#tk.Entry - input something
#tk.get - turns an input into a string
#tk.int - turns an input into an integer
#pack() places the label in the window, at the top and in the middle
#____.config - changes the text
#entry.delete(0, tk.END) - deletes the text from the text field
#side'left' - puts the widget on the left side of the screen (used inside pack())
#side'right' - puts the widget on the right side of the screen (used inside pack())
#padx & pady - adds space around the widget (if inside pack() it will add space around otherwise it will be added within)
#fill='x' - stretch a widget across the entire x axis (used inside pack())
#fill='y' - stretch a widget across the entire y axis (used inside pack())
#grid() places the widgets in rows and columns, like a table. Rows and columns are counted from 0:
#example of grid() ==> label.grid(row=0, column=0)
#Use bind() to connect an event to a function.
#example: entry.bind('<Return>', greet) - when i click the enter button on my keyboard, the function greet will run
#command=lambda: functionname(argument) - allows us to use the same function but for different arguments

import tkinter as tk

window = tk.Tk()
window.title("Pet Simulator")
window.geometry("1000x750")

myuser = {
    "display": "matthewh403",
    "real": "matthew",
    "password": "123",
}

login_frame = tk.Frame(window)
login_frame.pack(fill="both", expand=True)

title = tk.Label(login_frame, text="Login", fg="white", bg="black")
title.pack(fill="x")

form = tk.Frame(login_frame)
form.pack(pady=10)

tk.Label(form, text="Username").grid(row=0, column=0)
entry1 = tk.Entry(form)
entry1.grid(row=0, column=1)

tk.Label(form, text="Password").grid(row=1, column=0)
entry2 = tk.Entry(form, show="*")
entry2.grid(row=1, column=1)

label1 = tk.Label(login_frame)
label1.pack()

def start_game():
    login_frame.pack_forget()

    game_frame = tk.Frame(window)
    game_frame.pack(fill="both", expand=True)

    tk.Label(game_frame, text=f"Welcome, {myuser['real']}!").pack(pady=20)
    # Add your game widgets and call your game setup function here.

def un(event=None):
    user = entry1.get()
    password = entry2.get()

    if user == myuser["display"] and password == myuser["password"]:
        start_game()
    elif not user or not password:
        label1.config(text="Missing information, try again.")
    else:
        label1.config(text="Incorrect username or password.")

enter_button = tk.Button(login_frame, text="Enter", command=un)
enter_button.pack()

quit_button = tk.Button(login_frame, text="Quit", fg="red", command=window.destroy)
quit_button.pack()

entry1.bind("<Return>", un)
entry2.bind("<Return>", un)

window.mainloop()