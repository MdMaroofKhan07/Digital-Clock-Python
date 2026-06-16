# 🕒 Digital Clock Using Python Tkinter

A simple and elegant **Digital Clock Application** built using **Python** and **Tkinter**. This project displays the current time and date in a graphical user interface (GUI) and updates automatically every second.

## 📌 Features

- Real-time digital clock
- Displays hours, minutes, and seconds
- Shows current date
- Automatic update every second
- Clean and user-friendly interface
- Built entirely with Python's Tkinter library

## 🖼️ Preview

```
12:45:30 PM
06/16/26
```

## 🛠️ Technologies Used

- Python 3.x
- Tkinter (GUI Library)
- Time Module

## 📂 Project Structure

```
Digital-Clock/
│
├── digital_clock.py
├── README.md
```

## 🚀 Getting Started

### Prerequisites

Make sure Python is installed on your system.

Check Python version:

```bash
python --version
```

or

```bash
python3 --version
```



```

## 💻 Source Code Overview

### Import Required Modules

```python
import tkinter as tk
from time import strftime
```

### Create Main Window

```python
root = tk.Tk()
root.title("Digital Clock")
```

### Update Time Function

```python
def time():
    current_time = strftime('%H:%M:%S %p\n%D')
    label.config(text=current_time)
    label.after(1000, time)
```

### Start Application

```python
time()
root.mainloop()
```

## 📖 How It Works

1. Tkinter creates the GUI window.
2. The `strftime()` function retrieves the current time and date.
3. The label widget displays the information.
4. The `after()` method updates the display every 1000 milliseconds (1 second).
5. The application runs continuously until the window is closed.

## 🎯 Learning Objectives

This project helps beginners understand:

- Python GUI development
- Tkinter widgets
- Functions in Python
- Event-driven programming
- Real-time updates using `after()`
- Date and time handling

## 🔮 Future Enhancements

- Dark Mode Theme
- Multiple Time Zones
- Alarm Clock Feature
- Stopwatch
- Countdown Timer
- Day Name Display
- Full-Screen Clock Mode

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.


## 📜 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Developed with ❤️ using Python and Tkinter.

---

⭐ If you found this project useful, consider giving it a star on GitHub!