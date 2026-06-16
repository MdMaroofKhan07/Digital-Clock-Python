# Import the tkinter module for creating GUI applications
import tkinter as tk

# Import strftime from the time module to get current date and time
from time import strftime

# Create the main application window
root = tk.Tk()

# Set the title of the window
root.title("Digital Clock")


# Function to update the clock every second
def time():
    # Get the current time and date
    # %H = Hour (24-hour format)
    # %M = Minutes
    # %S = Seconds
    # %p = AM/PM
    # %D = Date (MM/DD/YY)
    current_time = strftime('%H:%M:%S %p\n%D')

    # Update the label with the current time and date
    label.config(text=current_time)

    # Call this function again after 1000 milliseconds (1 second)
    label.after(1000, time)


# Create a label widget to display the clock
label = tk.Label(
    root,
    font=('Calibri', 50, 'bold'),  # Font style and size
    background='yellow',           # Background color
    foreground='black'             # Text color
)

# Place the label at the center of the window
label.pack(anchor='center')

# Start updating the clock
time()

# Run the application continuously until the user closes it
root.mainloop()