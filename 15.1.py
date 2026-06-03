import tkinter as tk
from tkinter import messagebox


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Приложение для отслеживания погоды")
        self.root.geometry("450x500")
        self.root.configure(bg="#87CEEB")

        self.weather_db = {
            "москва": {
                "temp": "+5°C",
                "humidity": "78%",
                "wind": "3 м/с",
                "desc": "облачно",
                "icon": "1.jpg"
            },
            "санкт-петербург": {
                "temp": "+2°C",
                "humidity": "85%",
                "wind": "5 м/с",
                "desc": "дождь",
                "icon": "2.jpg"
            },
            "новосибирск": {
                "temp": "-15°C",
                "humidity": "82%",
                "wind": "4 м/с",
                "desc": "снег",
                "icon": "3.jpg"
            },
            "екатеринбург": {
                "temp": "-8°C",
                "humidity": "79%",
                "wind": "3 м/с",
                "desc": "пасмурно",
                "icon": "4.jpg"
            },
            "казань": {
                "temp": "0°C",
                "humidity": "80%",
                "wind": "4 м/с",
                "desc": "снег с дождём",
                "icon": "3.jpg"
            }
        }

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="🌤️ Прогноз погоды",
            font=("Arial", 24, "bold"),
            bg="#87CEEB",
            fg="#2c3e50"
        )
        title.pack(pady=20)

        frame_input = tk.Frame(self.root, bg="#87CEEB")
        frame_input.pack(pady=10)

        label_city = tk.Label(
            frame_input,
            text="Название города:",
            font=("Arial", 12),
            bg="#87CEEB",
            fg="#2c3e50"
        )
        label_city.pack(side=tk.LEFT, padx=5)

        self.entry_city = tk.Entry(
            frame_input,
            font=("Arial", 12),
            width=20,
            bg="white"
        )
        self.entry_city.pack(side=tk.LEFT, padx=5)
        self.entry_city.bind("<Return>", lambda event: self.show_weather())

        btn = tk.Button(
            self.root,
            text="Узнать погоду",
            font=("Arial", 12),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=5,
            command=self.show_weather
        )
        btn.pack(pady=10)

        self.frame_result = tk.Frame(
            self.root,
            bg="white",
            relief=tk.RAISED,
            bd=2
        )
        self.frame_result.pack(pady=20, padx=30, fill=tk.BOTH, expand=True)

        self.label_icon = tk.Label(
            self.frame_result,
            text="?",
            font=("Arial", 60),
            bg="white"
        )
        self.label_icon.pack(pady=20)

        self.label_temp = tk.Label(
            self.frame_result,
            text="--°C",
            font=("Arial", 32, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        self.label_temp.pack()

        self.label_desc = tk.Label(
            self.frame_result,
            text="",
            font=("Arial", 14),
            bg="white",
            fg="#7f8c8d"
        )
        self.label_desc.pack(pady=5)

        self.label_humidity = tk.Label(
            self.frame_result,
            text="Влажность: --",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        )
        self.label_humidity.pack(pady=5)

        self.label_wind = tk.Label(
            self.frame_result,
            text="Ветер: --",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        )
        self.label_wind.pack(pady=5)

        self.label_city = tk.Label(
            self.frame_result,
            text="",
            font=("Arial", 10, "italic"),
            bg="white",
            fg="#95a5a6"
        )
        self.label_city.pack(pady=10)

        hint = tk.Label(
            self.root,
            text="Доступные города: Москва, Санкт-Петербург, Новосибирск, Екатеринбург, Казань",
            font=("Arial", 9),
            bg="#87CEEB",
            fg="#2c3e50",
            wraplength=400
        )
        hint.pack(side=tk.BOTTOM, pady=10)

    def show_weather(self):
        city = self.entry_city.get().strip().lower()

        if not city:
            messagebox.showwarning("Внимание", "Пожалуйста, введите название города!")
            return

        if city in self.weather_db:
            data = self.weather_db[city]

            self.label_icon.config(text=data["icon"])
            self.label_temp.config(text=data["temp"])
            self.label_desc.config(text=data["desc"])
            self.label_humidity.config(text=f"Влажность: {data['humidity']}")
            self.label_wind.config(text=f"Ветер: {data['wind']}")
            self.label_city.config(text=f"{city.title()}")
        else:
            cities_list = ", ".join([c.title() for c in self.weather_db.keys()])
            messagebox.showerror(
                "Ошибка",
                f"Нет данных для города '{city.title()}'\n\nДоступные города:\n{cities_list}"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()