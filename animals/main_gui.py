import tkinter as tk
from tkinter import messagebox, simpledialog, scrolledtext

from zoo import Zoo
from manager import Manager
from exceptions import OzZooError


class OzZooGUI:
    """Tkinter GUI for the OzZoo simulation game."""

    def __init__(self, root):
        self.root = root
        self.root.title("OzZoo Simulation Game")
        self.root.geometry("900x650")

        manager_name = simpledialog.askstring("Manager", "Enter manager name:", initialvalue="Manager")
        if not manager_name:
            manager_name = "Manager"

        self.manager = Manager(manager_name)
        self.zoo = Zoo(name="OzZoo", starting_money=200)

        self._build_widgets()
        self.refresh_status()

    def _build_widgets(self):
        title = tk.Label(
            self.root,
            text=f"OzZoo Simulation Game - {self.manager}",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=10)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Build Enclosure", width=18, command=self.build_enclosure).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Buy Animal", width=18, command=self.buy_animal).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(button_frame, text="Buy Food", width=18, command=self.buy_food).grid(row=0, column=2, padx=5, pady=5)

        tk.Button(button_frame, text="Feed Enclosure", width=18, command=self.feed_enclosure).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Clean Enclosure", width=18, command=self.clean_enclosure).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(button_frame, text="Set Ticket Price", width=18, command=self.set_ticket_price).grid(row=1, column=2, padx=5, pady=5)

        tk.Button(button_frame, text="End Day", width=18, command=self.end_day).grid(row=2, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Refresh Status", width=18, command=self.refresh_status).grid(row=2, column=1, padx=5, pady=5)
        tk.Button(button_frame, text="Exit", width=18, command=self.root.quit).grid(row=2, column=2, padx=5, pady=5)

        self.status_box = scrolledtext.ScrolledText(self.root, width=100, height=28, font=("Consolas", 10))
        self.status_box.pack(padx=10, pady=10, fill="both", expand=True)

    def refresh_status(self):
        self.status_box.delete("1.0", tk.END)
        self.status_box.insert(tk.END, self.zoo.status_text())

    def build_enclosure(self):
        try:
            name = simpledialog.askstring("Build Enclosure", "Enclosure name:")
            if not name:
                return

            habitat = simpledialog.askstring("Build Enclosure", "Habitat type (forest/grassland/aviary):")
            if not habitat:
                return
            habitat = habitat.strip().lower()

            capacity = simpledialog.askinteger("Build Enclosure", "Capacity (1-10):", minvalue=1, maxvalue=10)
            if capacity is None:
                return

            self.zoo.build_enclosure(name, habitat, capacity)
            messagebox.showinfo("Success", "Enclosure built successfully.")
            self.refresh_status()

        except OzZooError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))

    def buy_animal(self):
        try:
            if not self.zoo.enclosures:
                messagebox.showwarning("No Enclosures", "Build an enclosure first.")
                return

            idx = simpledialog.askinteger(
                "Buy Animal",
                f"Enclosure index (0 to {len(self.zoo.enclosures) - 1}):",
                minvalue=0,
                maxvalue=len(self.zoo.enclosures) - 1
            )
            if idx is None:
                return

            animal_type = simpledialog.askstring("Buy Animal", "Animal type (koala/kangaroo/eagle):")
            if not animal_type:
                return
            animal_type = animal_type.strip().lower()

            animal_name = simpledialog.askstring("Buy Animal", "Animal name:")
            if not animal_name:
                animal_name = animal_type.title()

            self.zoo.buy_animal(idx, animal_type, animal_name)
            messagebox.showinfo("Success", "Animal purchased and placed successfully.")
            self.refresh_status()

        except OzZooError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))

    def buy_food(self):
        try:
            food = simpledialog.askstring("Buy Food", "Food type (eucalyptus/grass/meat):")
            if not food:
                return
            food = food.strip().lower()

            if food not in ("eucalyptus", "grass", "meat"):
                messagebox.showwarning("Invalid Food", "Choose eucalyptus, grass, or meat.")
                return

            qty = simpledialog.askinteger("Buy Food", "Quantity:", minvalue=1, maxvalue=999)
            if qty is None:
                return

            self.zoo.buy_food(food, qty)
            messagebox.showinfo("Success", "Food purchased successfully.")
            self.refresh_status()

        except OzZooError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))

    def feed_enclosure(self):
        try:
            if not self.zoo.enclosures:
                messagebox.showwarning("No Enclosures", "No enclosures to feed.")
                return

            idx = simpledialog.askinteger(
                "Feed Enclosure",
                f"Enclosure index (0 to {len(self.zoo.enclosures) - 1}):",
                minvalue=0,
                maxvalue=len(self.zoo.enclosures) - 1
            )
            if idx is None:
                return

            fed = self.zoo.feed_enclosure(idx)
            messagebox.showinfo("Feeding Result", f"Fed {fed} animals.")
            self.refresh_status()

        except OzZooError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))

    def clean_enclosure(self):
        try:
            if not self.zoo.enclosures:
                messagebox.showwarning("No Enclosures", "No enclosures to clean.")
                return

            idx = simpledialog.askinteger(
                "Clean Enclosure",
                f"Enclosure index (0 to {len(self.zoo.enclosures) - 1}):",
                minvalue=0,
                maxvalue=len(self.zoo.enclosures) - 1
            )
            if idx is None:
                return

            self.zoo.clean_enclosure(idx)
            messagebox.showinfo("Success", "Enclosure cleaned.")
            self.refresh_status()

        except OzZooError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))

    def set_ticket_price(self):
        try:
            new_price = simpledialog.askinteger("Set Ticket Price", "New ticket price (1-50):", minvalue=1, maxvalue=50)
            if new_price is None:
                return

            self.zoo.ticket_price = new_price
            messagebox.showinfo("Success", "Ticket price updated.")
            self.refresh_status()

        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))

    def end_day(self):
        try:
            report = self.zoo.advance_day()

            msg = [
                f"Visitors: {report['visitors']}",
                f"Income: ${report['income']}"
            ]

            if report["births"]:
                msg.append("Births:")
                msg.extend(report["births"])

            if report["deaths"] > 0:
                msg.append(f"Deaths: {report['deaths']}")

            if report["event"]:
                msg.append(f"Event: {report['event']}")

            messagebox.showinfo("Day Report", "\n".join(msg))
            self.refresh_status()

        except OzZooError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Unexpected Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = OzZooGUI(root)
    root.mainloop()