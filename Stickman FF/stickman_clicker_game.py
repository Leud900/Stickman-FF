
import tkinter as tk
from tkinter import ttk, messagebox
import json, os

SAVE_FILE = "stickman_clicker_save.json"

class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("Stickman Empire Clicker")
        self.root.geometry("1100x700")

        self.money = 0
        self.click_power = 1
        self.auto_income = 0
        self.dark_mode = False

        self.upgrades = {
            "Better Fingers": {"cost": 25, "type": "click", "value": 1},
            "Gloves": {"cost": 100, "type": "click", "value": 5},
            "Training": {"cost": 500, "type": "click", "value": 25},
            "Worker": {"cost": 50, "type": "auto", "value": 1},
            "Factory": {"cost": 300, "type": "auto", "value": 5},
            "City": {"cost": 2000, "type": "auto", "value": 30},
            "Bank": {"cost": 10000, "type": "auto", "value": 150},
            "Space Mine": {"cost": 50000, "type": "auto", "value": 800},
        }

        self.setup_ui()
        self.load_game()
        self.tick()

    def setup_ui(self):
        top = tk.Frame(self.root)
        top.pack(fill="x")

        self.money_label = tk.Label(top, text="Money: $0", font=("Arial", 20, "bold"))
        self.money_label.pack(side="left", padx=10, pady=10)

        self.power_label = tk.Label(top, text="Click Power: 1")
        self.power_label.pack(side="left", padx=20)

        self.auto_label = tk.Label(top, text="Auto Income: 0/s")
        self.auto_label.pack(side="left", padx=20)

        main = tk.Frame(self.root)
        main.pack(fill="both", expand=True)

        center = tk.Frame(main)
        center.pack(side="left", fill="both", expand=True)

        self.canvas = tk.Canvas(center, width=500, height=500, bg="white")
        self.canvas.pack(pady=20)

        self.draw_stickman()

        click_btn = tk.Button(
            center,
            text="CLICK STICKMAN",
            font=("Arial", 18, "bold"),
            command=self.click_money
        )
        click_btn.pack()

        right = tk.Frame(main, width=350)
        right.pack(side="right", fill="y")

        notebook = ttk.Notebook(right)
        notebook.pack(fill="both", expand=True)

        shop_tab = tk.Frame(notebook)
        stats_tab = tk.Frame(notebook)
        settings_tab = tk.Frame(notebook)

        notebook.add(shop_tab, text="Shop")
        notebook.add(stats_tab, text="Stats")
        notebook.add(settings_tab, text="Settings")

        self.shop_frame = shop_tab
        self.build_shop()

        self.stats_text = tk.Label(stats_tab, justify="left", anchor="nw")
        self.stats_text.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(settings_tab, text="Toggle Dark Mode", command=self.toggle_theme).pack(pady=10)
        tk.Button(settings_tab, text="Save Game", command=self.save_game).pack(pady=10)
        tk.Button(settings_tab, text="Reset Progress", command=self.reset_game).pack(pady=10)

    def draw_stickman(self):
        c = self.canvas
        c.delete("all")
        c.create_oval(210, 60, 290, 140, fill="black")
        c.create_line(250, 140, 250, 280, width=4)
        c.create_line(190, 200, 310, 200, width=4)
        c.create_line(250, 280, 200, 360, width=4)
        c.create_line(250, 280, 300, 360, width=4)

    def click_money(self):
        self.money += self.click_power
        self.update_ui()

    def buy_upgrade(self, name):
        item = self.upgrades[name]

        if self.money < item["cost"]:
            return

        self.money -= item["cost"]

        if item["type"] == "click":
            self.click_power += item["value"]
        else:
            self.auto_income += item["value"]

        item["cost"] = int(item["cost"] * 1.6)
        self.update_ui()
        self.build_shop()

    def build_shop(self):
        for w in self.shop_frame.winfo_children():
            w.destroy()

        for name, data in self.upgrades.items():
            text = f"{name} - ${data['cost']}"
            tk.Button(
                self.shop_frame,
                text=text,
                command=lambda n=name: self.buy_upgrade(n)
            ).pack(fill="x", padx=5, pady=3)

    def update_ui(self):
        self.money_label.config(text=f"Money: ${int(self.money)}")
        self.power_label.config(text=f"Click Power: {self.click_power}")
        self.auto_label.config(text=f"Auto Income: {self.auto_income}/s")

        self.stats_text.config(
            text=(
                f"Money: ${int(self.money)}\n"
                f"Click Power: {self.click_power}\n"
                f"Auto Income: {self.auto_income}/s\n"
                f"Upgrades Available: {len(self.upgrades)}"
            )
        )

    def tick(self):
        self.money += self.auto_income
        self.update_ui()
        self.root.after(1000, self.tick)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        bg = "#202020" if self.dark_mode else "white"
        fg = "white" if self.dark_mode else "black"
        self.root.configure(bg=bg)

        for widget in self.root.winfo_children():
            try:
                widget.configure(bg=bg, fg=fg)
            except:
                pass

    def save_game(self):
        data = {
            "money": self.money,
            "click_power": self.click_power,
            "auto_income": self.auto_income,
            "upgrades": self.upgrades,
        }

        with open(SAVE_FILE, "w") as f:
            json.dump(data, f)

        messagebox.showinfo("Saved", "Game saved successfully!")

    def load_game(self):
        if not os.path.exists(SAVE_FILE):
            return

        try:
            with open(SAVE_FILE, "r") as f:
                data = json.load(f)

            self.money = data["money"]
            self.click_power = data["click_power"]
            self.auto_income = data["auto_income"]
            self.upgrades = data["upgrades"]
            self.update_ui()
        except:
            pass

    def reset_game(self):
        if messagebox.askyesno("Reset", "Delete all progress?"):
            self.money = 0
            self.click_power = 1
            self.auto_income = 0
            if os.path.exists(SAVE_FILE):
                os.remove(SAVE_FILE)
            self.update_ui()

root = tk.Tk()
Game(root)
root.mainloop()
