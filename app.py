import tkinter as tk
from tkinter import ttk

# screen display
window = tk.Tk()
window.title('Pet Simulator')
window.geometry('1000x750')

#login data
myuser = {
    'display': 'matthewh403',
    'real': 'matthew',
    'password': '123'
}

#frame to hold all widgets together, it covers the entire screen
login_frame = tk.Frame(window)
login_frame.pack(fill="both", expand=True)

title = tk.Label(login_frame, text='Login', fg='white', bg='black')
title.pack(fill='x')

#frame to hold 'username' and 'password' together
form = tk.Frame(login_frame)
form.pack(pady=10)

#level bar
progress = 0

#start the game:
def load():
    login_frame.pack_forget()

    game_frame = tk.Frame(window)
    game_frame.pack(fill="both", expand=True)

    tk.Label(game_frame, text=f"Welcome to Pet simulator, {myuser['real']}!").pack(pady=20)

    tk.Label(game_frame, text='Enter Pet Name').pack()
    petname = tk.Entry(game_frame)
    petname.delete(0, tk.END)
    pname = petname.get()
    petname.bind('<Return>', tk.Label(game_frame, text=f'Pet Name: {pname}').pack())

#login function
def un(event=None):
    user = entry1.get()
    password = entry2.get()

    if user == myuser["display"] and password == myuser["password"]:
        load()
    elif not user or not password:
        label1.config(text="Missing information, try again.")
    else:
        label1.config(text="Incorrect username or password.")

#enter username
tk.Label(form, text="Username").grid(row=0, column=0)
entry1 = tk.Entry(form)
entry1.grid(row=0, column=1)
entry1.delete(0, tk.END)

#enter password
tk.Label(form, text="Password").grid(row=1, column=0)
entry2 = tk.Entry(form, show="*")
entry2.grid(row=1, column=1)
entry2.delete(0, tk.END)

enter_button = tk.Button(login_frame, text='Enter', command=un)
enter_button.pack()

quit_button = tk.Button(login_frame, text='Quit', fg='red',
                        command=window.destroy)
quit_button.pack()

label1 = tk.Label(login_frame, font=(24))
label1.pack()


entry1.bind('<Return>', un)
entry2.bind('<Return>', un)


window.mainloop()