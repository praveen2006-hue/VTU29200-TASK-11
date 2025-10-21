import tkinter as tk
from datetime import datetime

def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    time_label.config(text=current_time)
    time_label.after(1000, update_time)  # Update every 1000 ms (1 second)

# Create the main window
root = tk.Tk()
root.title("Digital Clock")

# Define font style and appearance
style = "calibri"
size = 40
font_style = (style, size, "bold")

# Create the label to display time
time_label = tk.Label(
    root,
    font=font_style,
    anchor="center",         # Centers text within the label
    background='purple',
    foreground='white'
)

# Make label fill the entire window and resize dynamically
time_label.pack(fill=tk.BOTH, expand=True)

# Start updating the time
update_time()

# Run the main event loop
root.mainloop()
