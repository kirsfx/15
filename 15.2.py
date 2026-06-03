import tkinter as tk
from tkinter import messagebox
import random


class HistoricalPlacesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Исторические достопримечательности")
        self.root.geometry("550x600")
        self.root.configure(bg="#2c3e50")

        self.places_db = {
            "москва": [
                {
                    "name": "Красная площадь",
                    "description": "Главная площадь Москвы, возникла в XV веке. Здесь находятся Собор Василия Блаженного, Исторический музей и Мавзолей Ленина.",
                    "year": "1493",
                    "type": "🏛️ Площадь"
                },
                {
                    "name": "Московский Кремль",
                    "description": "Древнейшая часть Москвы, резиденция президента России. На территории находятся Царь-пушка и Царь-колокол.",
                    "year": "1156",
                    "type": "🏰 Крепость"
                },
                {
                    "name": "Большой театр",
                    "description": "Знаменитый театр оперы и балета, открыт в 1825 году. Символ русской культуры.",
                    "year": "1825",
                    "type": "🎭 Театр"
                },
                {
                    "name": "Третьяковская галерея",
                    "description": "Главный музей русского изобразительного искусства. Основан купцом Павлом Третьяковым в 1856 году.",
                    "year": "1856",
                    "type": "🖼️ Музей"
                }
            ],
            "санкт-петербург": [
                {
                    "name": "Эрмитаж",
                    "description": "Один из крупнейших художественных музеев мира. Находится в Зимнем дворце, построенном в 1762 году.",
                    "year": "1764",
                    "type": "🖼️ Музей"
                },
                {
                    "name": "Петропавловская крепость",
                    "description": "Заложена Петром I в 1703 году. Считается днём основания Санкт-Петербурга.",
                    "year": "1703",
                    "type": "🏰 Крепость"
                },
                {
                    "name": "Исаакиевский собор",
                    "description": "Крупнейший православный храм города, строился 40 лет (1818-1858).",
                    "year": "1858",
                    "type": "⛪ Собор"
                },
                {
                    "name": "Разводные мосты",
                    "description": "Знаменитая петербургская традиция: ночью мосты разводят для прохода кораблей. Особенно красив Дворцовый мост.",
                    "year": "1916",
                    "type": "🌉 Мост"
                }
            ],
            "новосибирск": [
                {
                    "name": "Новосибирский зоопарк",
                    "description": "Один из крупнейших зоопарков России, содержит более 10 000 животных. Известен программой сохранения редких видов.",
                    "year": "1947",
                    "type": "🦁 Зоопарк"
                },
                {
                    "name": "Театр оперы и балета (НОВАТ)",
                    "description": "Крупнейший театр в Сибири. Здание имеет самый большой в России театральный купол.",
                    "year": "1945",
                    "type": "🎭 Театр"
                },
                {
                    "name": "Академгородок",
                    "description": "Научный центр Сибирского отделения РАН, основан в 1957 году. Уникальное место, где наука и природа объединены.",
                    "year": "1957",
                    "type": "🔬 Научный центр"
                }
            ],
            "екатеринбург": [
                {
                    "name": "Храм на Крови",
                    "description": "Построен на месте дома инженера Ипатьева, где в 1918 году была расстреляна семья последнего императора.",
                    "year": "2003",
                    "type": "⛪ Храм"
                },
                {
                    "name": "Плотина городского пруда",
                    "description": "Исторический центр города. Плотина была построена в 1723 году вместе с заводом-крепостью.",
                    "year": "1723",
                    "type": "🌊 Плотина"
                },
                {
                    "name": "Ельцин-центр",
                    "description": "Музей первого президента России Бориса Ельцина. Современный музейно-образовательный комплекс.",
                    "year": "2015",
                    "type": "🏛️ Музей"
                }
            ],
            "казань": [
                {
                    "name": "Казанский Кремль",
                    "description": "Объект Всемирного наследия ЮНЕСКО. Здесь находятся мечеть Кул-Шариф и падающая башня Сююмбике.",
                    "year": "XVI век",
                    "type": "🏰 Кремль"
                },
                {
                    "name": "Мечеть Кул-Шариф",
                    "description": "Главная мечеть Татарстана, воссоздана в 2005 году. Названа в честь последнего имама Казанского ханства.",
                    "year": "2005",
                    "type": "🕌 Мечеть"
                },
                {
                    "name": "Остров-град Свияжск",
                    "description": "Уникальный исторический остров, основанный Иваном Грозным в 1551 году. Всего за 4 недели построили крепость.",
                    "year": "1551",
                    "type": "🏝️ Остров"
                }
            ]
        }

        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="🏛️ Исторические достопримечательности",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        title.pack(pady=20)

        frame_input = tk.Frame(self.root, bg="#2c3e50")
        frame_input.pack(pady=15)

        label_city = tk.Label(
            frame_input,
            text="Название города:",
            font=("Arial", 12),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        label_city.pack(side=tk.LEFT, padx=5)

        self.entry_city = tk.Entry(
            frame_input,
            font=("Arial", 12),
            width=20,
            bg="#ecf0f1"
        )
        self.entry_city.pack(side=tk.LEFT, padx=5)
        self.entry_city.bind("<Return>", lambda event: self.show_places())

        btn = tk.Button(
            self.root,
            text="🔍 Показать достопримечательности",
            font=("Arial", 11),
            bg="#e74c3c",
            fg="white",
            padx=15,
            pady=5,
            cursor="hand2",
            command=self.show_places
        )
        btn.pack(pady=10)

        self.frame_result = tk.Frame(
            self.root,
            bg="#34495e",
            relief=tk.RAISED,
            bd=2
        )
        self.frame_result.pack(pady=15, padx=20, fill=tk.BOTH, expand=True)

        self.label_title1 = tk.Label(
            self.frame_result,
            text="",
            font=("Arial", 14, "bold"),
            bg="#34495e",
            fg="#f1c40f",
            anchor="w",
            justify=tk.LEFT
        )
        self.label_title1.pack(pady=(15, 5), padx=15, anchor="w")

        self.label_desc1 = tk.Label(
            self.frame_result,
            text="",
            font=("Arial", 11),
            bg="#34495e",
            fg="#ecf0f1",
            wraplength=450,
            justify=tk.LEFT,
            anchor="w"
        )
        self.label_desc1.pack(pady=(0, 10), padx=15, anchor="w")

        separator = tk.Frame(self.frame_result, height=2, bg="#2c3e50")
        separator.pack(fill=tk.X, padx=15, pady=5)

        self.label_title2 = tk.Label(
            self.frame_result,
            text="",
            font=("Arial", 14, "bold"),
            bg="#34495e",
            fg="#f1c40f",
            anchor="w",
            justify=tk.LEFT
        )
        self.label_title2.pack(pady=(10, 5), padx=15, anchor="w")

        self.label_desc2 = tk.Label(
            self.frame_result,
            text="",
            font=("Arial", 11),
            bg="#34495e",
            fg="#ecf0f1",
            wraplength=450,
            justify=tk.LEFT,
            anchor="w"
        )
        self.label_desc2.pack(pady=(0, 15), padx=15, anchor="w")

        hint = tk.Label(
            self.root,
            text="💡 Доступные города: Москва, Санкт-Петербург, Новосибирск, Екатеринбург, Казань",
            font=("Arial", 9),
            bg="#2c3e50",
            fg="#7f8c8d"
        )
        hint.pack(side=tk.BOTTOM, pady=10)

    def show_places(self):
        city = self.entry_city.get().strip().lower()

        if not city:
            messagebox.showwarning("Внимание", "Пожалуйста, введите название города!")
            return

        if city in self.places_db:
            places = self.places_db[city]

            selected = random.sample(places, min(2, len(places)))

            self.label_title1.config(text=f"{selected[0]['type']} {selected[0]['name']} (Год: {selected[0]['year']})")
            self.label_desc1.config(text=f"📖 {selected[0]['description']}")

            self.label_title2.config(text=f"{selected[1]['type']} {selected[1]['name']} (Год: {selected[1]['year']})")
            self.label_desc2.config(text=f"📖 {selected[1]['description']}")
        else:
            cities_list = ", ".join([c.title() for c in self.places_db.keys()])
            messagebox.showerror(
                "Ошибка",
                f"Нет данных для города '{city.title()}'\n\nДоступные города:\n{cities_list}"
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = HistoricalPlacesApp(root)
    root.mainloop()