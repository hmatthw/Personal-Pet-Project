import tkinter as tk

# screen display
window = tk.Tk()
window.title('Pet Simulator')
window.geometry('1000x750')

count = 0

def plus():
    global count
    count += 1
    label.config(text=count)

label = tk.Label(window, text=0,
                 font=("Arial", 24))
label.pack()

button = tk.Button(window, text="Add 1",
                   command=plus)
button.pack()

quit_button = tk.Button(window, text='Quit',
                        command=window.destroy)
quit_button.pack()
window.mainloop()







window.mainloop()