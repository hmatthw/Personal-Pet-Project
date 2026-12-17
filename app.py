import tkinter as tk

# screen display
window = tk.Tk()
window.title('Pet Simulator')
window.geometry('1000x750')

test = tk.Frame()
test.pack(pady=10)

def un():
    user = entry1.get()
    gmail = entry2.get()
    label1.config(text='Hello ' + user + ', '+ gmail)

title = tk.Label(window, text='Login', fg='white', bg='black')
title.pack(fill='x')

username = tk.Label(test, text='Name')
username.grid(row=2,column=0)
entry1 = tk.Entry(test)
entry1.grid(row=2,column=1)

email = tk.Label(test, text='Email')
email.grid(row=3, column=0)
entry2 = tk.Entry(test)
entry2.grid(row=3,column=1)

enter_button = tk.Button(window, text='Enter', command=un)
enter_button.pack()

quit_button = tk.Button(window, text='Quit', fg='red',
                        command=window.destroy)
quit_button.pack()

label1 = tk.Label(window)
label1.pack()
window.mainloop()







window.mainloop()