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