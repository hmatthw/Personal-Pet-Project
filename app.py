import tkinter as tk

#tkinter functions
#tk.Label - shows text on screen
#tk.Button - creates a button (requires a function to do something  tho)
#tk.Entry - input something
#tk.get - turns an input into a string
#tk.int - turns an input into an integer
#label.config - changes the text

# screen display
window = tk.Tk()
window.title('Pet Simulator')
window.geometry('1000x750')

def greet():
    name = entry.get()
    label.config(text='Hello ' + name)

def double():
    value = int(number.get())
    label.config(text=value * 2)

double_button = tk.Button(window, text='Double', fg='blue', command=double)
double_button.pack()

number = tk.Entry(window)
number.pack()

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text='Greet', fg='green',command=greet)
button.pack()

label = tk.Label(window)
label.pack()

#Quit Button
quit_button = tk.Button(window, text='Quit', fg='red',
                        command=window.destroy)
quit_button.pack()
window.mainloop()







window.mainloop()