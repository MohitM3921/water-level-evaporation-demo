
import tkinter as tk
from tkinter import messagebox


class WaterEvaporationDemo:

    def __init__(self, root):
        self.root = root
        self.root.title("Water-Level Evaporation Demo")
        self.root.geometry("850x700")
        self.root.minsize(650, 600)
        self.root.configure(bg="#eaf6fa")

        # Tank configuration
        self.tank_height = 30
        self.water_level = 27
        self.initial_level = 27
        self.evaporation_rate = 1
        self.day = 0

        self.create_interface()
        self.draw_tank()
        self.update_readings()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="💧 Water-Level Evaporation Demo",
            font=("Arial", 22, "bold"),
            bg="#eaf6fa",
            fg="#075985"
        )
        title.pack(pady=(20, 5))

        subtitle = tk.Label(
            self.root,
            text="Observe how aquarium water decreases over time",
            font=("Arial", 11),
            bg="#eaf6fa",
            fg="#456879"
        )
        subtitle.pack(pady=5)

        self.main_frame = tk.Frame(
            self.root,
            bg="white",
            padx=20,
            pady=15
        )
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        tk.Label(
            self.main_frame,
            text="Aquarium Side View",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#075985"
        ).pack(pady=8)

        self.canvas = tk.Canvas(
            self.main_frame,
            width=650,
            height=360,
            bg="#f5fcff",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        # Information cards
        info_frame = tk.Frame(
            self.main_frame,
            bg="white"
        )
        info_frame.pack(fill="x", pady=12)

        self.day_label = tk.Label(
            info_frame,
            text="Day: 0",
            font=("Arial", 13, "bold"),
            bg="#e0f2fe",
            fg="#075985",
            padx=15,
            pady=12
        )
        self.day_label.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        self.level_label = tk.Label(
            info_frame,
            text="Water: 27 cm",
            font=("Arial", 13, "bold"),
            bg="#dcfce7",
            fg="#166534",
            padx=15,
            pady=12
        )
        self.level_label.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        self.loss_label = tk.Label(
            info_frame,
            text="Evaporated: 0 cm",
            font=("Arial", 13, "bold"),
            bg="#fef3c7",
            fg="#92400e",
            padx=15,
            pady=12
        )
        self.loss_label.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        # Controls
        control_frame = tk.Frame(
            self.main_frame,
            bg="white"
        )
        control_frame.pack(pady=12)

        tk.Label(
            control_frame,
            text="Days to advance:",
            font=("Arial", 11, "bold"),
            bg="white"
        ).grid(row=0, column=0, padx=8)

        self.day_step = tk.IntVar(value=1)

        self.stepper = tk.Spinbox(
            control_frame,
            from_=1,
            to=30,
            width=5,
            textvariable=self.day_step,
            font=("Arial", 12)
        )
        self.stepper.grid(row=0, column=1, padx=8)

        self.advance_button = tk.Button(
            control_frame,
            text="Advance Days",
            command=self.advance_days,
            bg="#0284c7",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=9,
            relief="flat"
        )
        self.advance_button.grid(
            row=0, column=2, padx=8
        )

        self.reset_button = tk.Button(
            control_frame,
            text="Reset Simulation",
            command=self.reset_simulation,
            bg="#dc5555",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=9,
            relief="flat"
        )
        self.reset_button.grid(
            row=0, column=3, padx=8
        )

        self.status_label = tk.Label(
            self.main_frame,
            text="Status: Normal water level",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#15803d"
        )
        self.status_label.pack(pady=8)

        tk.Label(
            self.main_frame,
            text="Evaporation rate: 1 cm per day",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        ).pack(pady=5)

    def draw_tank(self):

        self.canvas.delete("all")

        # Tank dimensions
        left = 160
        right = 490
        top = 35
        bottom = 335

        pixels_per_cm = 10

        # Tank background
        self.canvas.create_rectangle(
            left, top, right, bottom,
            fill="#f0f9ff",
            outline="#256d85",
            width=5
        )

        # Water level
        water_height = self.water_level * pixels_per_cm
        water_top = bottom - water_height

        self.canvas.create_rectangle(
            left + 4,
            water_top,
            right - 4,
            bottom - 4,
            fill="#38bdf8",
            outline=""
        )

        # Water surface
        self.canvas.create_line(
            left + 5,
            water_top,
            right - 5,
            water_top,
            fill="#0369a1",
            width=3
        )

        # Water level label
        self.canvas.create_text(
            right + 75,
            water_top,
            text=f"{self.water_level} cm",
            font=("Arial", 12, "bold"),
            fill="#075985"
        )

        # Measurement scale
        for cm in range(0, 31, 5):

            y = bottom - (cm * pixels_per_cm)

            self.canvas.create_line(
                left - 15,
                y,
                left - 5,
                y,
                fill="#334155",
                width=2
            )

            self.canvas.create_text(
                left - 35,
                y,
                text=str(cm),
                font=("Arial", 9),
                fill="#334155"
            )

        self.canvas.create_text(
            left - 35,
            top - 15,
            text="cm",
            font=("Arial", 9, "bold"),
            fill="#334155"
        )

        # Gravel
        self.canvas.create_rectangle(
            left + 4,
            bottom - 25,
            right - 4,
            bottom - 4,
            fill="#bfa47a",
            outline=""
        )

        # Decorative aquarium plants
        for x in [210, 280, 430]:
            self.canvas.create_line(
                x, bottom - 25,
                x - 12, bottom - 65,
                fill="#15803d",
                width=5
            )

            self.canvas.create_line(
                x, bottom - 25,
                x + 12, bottom - 70,
                fill="#16a34a",
                width=5
            )

        # Decorative fish
        if self.water_level >= 5:

            fish_y = max(
                top + 30,
                min(water_top + 45, bottom - 70)
            )

            self.canvas.create_oval(
                280, fish_y,
                315, fish_y + 18,
                fill="#f97316",
                outline="#c2410c"
            )

            self.canvas.create_polygon(
                280, fish_y + 9,
                268, fish_y + 1,
                268, fish_y + 17,
                fill="#f97316",
                outline="#c2410c"
            )

        # Tank labels
        self.canvas.create_text(
            325, 15,
            text="AQUARIUM TANK",
            font=("Arial", 11, "bold"),
            fill="#075985"
        )

        # Evaporation arrows
        if self.water_level > 0:

            for x in [240, 325, 410]:
                self.canvas.create_text(
                    x, max(25, water_top - 20),
                    text="↑",
                    font=("Arial", 17, "bold"),
                    fill="#0ea5e9"
                )

    def update_readings(self):

        self.day_label.config(
            text=f"Day: {self.day}"
        )

        self.level_label.config(
            text=f"Water: {self.water_level} cm"
        )

        evaporated = (
            self.initial_level - self.water_level
        )

        self.loss_label.config(
            text=f"Evaporated: {evaporated} cm"
        )

        if self.water_level > 20:
            status = "Status: Normal water level"
            color = "#15803d"

        elif self.water_level > 10:
            status = "Status: Water level decreasing"
            color = "#d97706"

        elif self.water_level > 0:
            status = "Status: Low water level!"
            color = "#dc2626"

        else:
            status = "Status: Tank is empty!"
            color = "#b91c1c"

        self.status_label.config(
            text=status,
            fg=color
        )

        self.draw_tank()

        if self.water_level <= 0:
            self.advance_button.config(
                state="disabled"
            )
        else:
            self.advance_button.config(
                state="normal"
            )

    def advance_days(self):

        try:
            days = int(self.day_step.get())

            if days < 1 or days > 30:
                raise ValueError

        except (ValueError, tk.TclError):
            messagebox.showerror(
                "Invalid Input",
                "Enter a number between 1 and 30."
            )
            return

        self.day += days

        reduction = days * self.evaporation_rate

        self.water_level = max(
            0,
            self.water_level - reduction
        )

        self.update_readings()

    def reset_simulation(self):

        self.day = 0
        self.water_level = self.initial_level

        self.day_step.set(1)

        self.update_readings()


if __name__ == "__main__":

    root = tk.Tk()

    app = WaterEvaporationDemo(root)

    root.mainloop()
