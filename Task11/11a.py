import tkinter as tk
from datetime import datetime

def calculate_age():
    today = datetime.now()
    birth_date = datetime(int(year_entry.get()), int(month_entry.get()), int(day_entry.get()))
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    result_label.config(text=f"Your age is {age}")

# Create the main window
root = tk.Tk()
root.title("Age Calculator")

# Name label and entry
tk.Label(root, text="Name:", width=50).pack()
name_entry = tk.Entry(root)
name_entry.pack()

# Year of birth
tk.Label(root, text="Year of Birth:").pack()
year_entry = tk.Entry(root)
year_entry.pack()

# Month of birth
tk.Label(root, text="Month of Birth:").pack()
month_entry = tk.Entry(root)
month_entry.pack()

# Day of birth
tk.Label(root, text="Day of Birth:").pack()
day_entry = tk.Entry(root)
day_entry.pack()

# Calculate button
tk.Button(
    root,
    text="Calculate Age",
    background='pink',
    foreground='black',
    command=calculate_age
).pack()

# Result label
result_label = tk.Label(root, text="")
result_label.pack()

# Run the application
root.mainloop()
  
