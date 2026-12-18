import tkinter as tk

# screen display
window = tk.Tk()
window.title('Pet Simulator')
window.geometry('1000x750')

def un(event=None):
    user = entry1.get()
    gmail = entry2.get()
    label1.config(text='Hello ' + user)

title = tk.Label(window, text='Login', fg='white', bg='black')
title.pack(fill='x')

test = tk.Frame()
test.pack(pady=10)

username = tk.Label(test, text='Name')
username.grid(row=2,column=0)
entry1 = tk.Entry(test)
entry1.grid(row=2,column=1)
entry1.delete(0, tk.END)
entry1.bind('<Return>', un)

email = tk.Label(test, text='Email')
email.grid(row=3, column=0)
entry2 = tk.Entry(test)
entry2.grid(row=3,column=1)
entry2.delete(0, tk.END)

enter_button = tk.Button(window, text='Enter', command=un)
enter_button.pack()

quit_button = tk.Button(window, text='Quit', fg='red',
                        command=window.destroy)
quit_button.pack()

label1 = tk.Label(window, font=(24))
label1.pack()









window.mainloop()