import tkinter as tk
from tkinter import messagebox
import random

class ScratchCardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Scratch Card Effect 💖")
        self.root.geometry("500x400")
        self.root.configure(bg="#ffeef5")

        # Card Frame
        self.card = tk.Frame(root, bg="white", width=350, height=200,
                             highlightthickness=0, bd=0)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.card.configure(highlightbackground="pink")

        # Title
        self.title = tk.Label(self.card, text="💖 Happy Day 💖",
                              font=("Comic Sans MS", 22, "bold"),
                              fg="#ff6fae", bg="white")
        self.title.pack(pady=10)

        # Message
        self.message = tk.Label(self.card,
                                text="You are special and loved.\nWishing you lots of happiness today and always!",
                                font=("Comic Sans MS", 12),
                                fg="#444", bg="white", wraplength=300,
                                justify="center")
        self.message.pack(pady=5)

        # Button
        self.button = tk.Button(self.card, text="Open Surprise 🎁",
                                font=("Comic Sans MS", 12, "bold"),
                                bg="#ff6fae", fg="white", activebackground="#ff4f94",
                                activeforeground="white", relief="flat",
                                command=self.show_surprise)
        self.button.pack(pady=10)

        # Canvas for hearts animation
        self.canvas = tk.Canvas(root, width=500, height=400,
                                bg="#ffeef5", highlightthickness=0)
        self.canvas.place(x=0, y=0)

        self.hearts = []
        self.animate_hearts()

    def show_surprise(self):
        messagebox.showinfo("Surprise 💝", "✨ You are amazing! ✨\nKeep smiling 😊")

    def create_heart(self):
        x = random.randint(50, 450)
        y = 420
        size = random.randint(15, 25)
        color = "#ff6fae"

        # Draw heart using polygons + circles
        heart = self.canvas.create_polygon(
            x, y,
            x + size, y + size,
            x - size, y + size,
            fill=color, outline=color
        )
        circle1 = self.canvas.create_oval(x - size, y - size,
                                          x, y, fill=color, outline=color)
        circle2 = self.canvas.create_oval(x, y - size,
                                          x + size, y, fill=color, outline=color)

        return [heart, circle1, circle2]

    def animate_hearts(self):
        # Create new hearts randomly
        if random.random() < 0.1:
            self.hearts.append(self.create_heart())

        # Move existing hearts
        for heart_parts in self.hearts:
            for part in heart_parts:
                self.canvas.move(part, 0, -2)

        # Remove hearts that go off screen
        for heart_parts in self.hearts[:]:
            x1, y1, x2, y2 = self.canvas.bbox(heart_parts[0])
            if y2 < -10:
                for part in heart_parts:
                    self.canvas.delete(part)
                self.hearts.remove(heart_parts)

        self.root.after(50, self.animate_hearts)


if __name__ == "__main__":
    root = tk.Tk()
    app = ScratchCardApp(root)
    root.mainloop()
