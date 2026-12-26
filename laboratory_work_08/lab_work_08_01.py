import tkinter as tk
from pathlib import Path

DATA_FILE = Path("coffee.txt")
SAMPLE = """Арабика;650;950
Робуста;420;640
Либерика;800;1150
Эксцельса;720;1040
Мокка;900;1350
Бурбон;850;1250
"""


def read_data(path):
    names, wholesale, retail = [], [], []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            name, low, high = line.strip().split(";")
            if float(low) < 0 or float(high) < 0:
                raise ValueError("цена не может быть отрицательной")
            names.append(name)
            wholesale.append(float(low))
            retail.append(float(high))
    if not names:
        raise ValueError("файл пуст")
    return names, wholesale, retail


def draw_chart(canvas, count, wholesale, retail, names):
    canvas.delete("all")
    width = canvas.winfo_width()
    height = canvas.winfo_height()
    left, right, top, bottom = 90, 40, 90, 150
    plot_width = width - left - right
    plot_height = height - top - bottom
    base = height - bottom
    max_price = max(wholesale + retail) or 1

    canvas.create_text(width / 2, 25, font=("Arial", 16, "bold"),
                       text="Оптовые и розничные цены на кофе")
    canvas.create_line(left, base, width - right, base, arrow=tk.LAST)
    canvas.create_line(left, base, left, top - 20, arrow=tk.LAST)
    canvas.create_text(left, top - 35, text="Цена, руб./кг")
    canvas.create_text(width - right, base + 15, text="Сорт", anchor="e")

    for i in range(6):
        y = base - plot_height * i / 5
        canvas.create_line(left - 5, y, left, y)
        canvas.create_text(left - 10, y, anchor="e",
                           text=f"{max_price * i / 5:.0f}")

    step = plot_width / count
    bar = step * 0.35
    for i in range(count):
        x = left + step * i + step * 0.15
        for shift, value, color in ((0, wholesale[i], "steelblue"),
                                    (bar, retail[i], "orange")):
            y = base - plot_height * value / max_price
            canvas.create_rectangle(x + shift, y, x + shift + bar, base,
                                    fill=color)
            canvas.create_text(x + shift + bar / 2, y - 10,
                               text=f"{value:.0f}")
        canvas.create_text(x + bar, base + 10, text=names[i],
                           angle=90, anchor="e")

    for i, (label, color) in enumerate((("Оптовая", "steelblue"),
                                        ("Розничная", "orange"))):
        y = 50 + i * 20
        canvas.create_rectangle(width - 170, y - 7, width - 155, y + 7,
                                fill=color)
        canvas.create_text(width - 145, y, text=label, anchor="w")


class CoffeeChart:
    def __init__(self, root, names, wholesale, retail):
        self.names = names
        self.wholesale = wholesale
        self.retail = retail
        self.canvas = tk.Canvas(root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", self.redraw)

    def redraw(self, _event):
        draw_chart(self.canvas, len(self.names), self.wholesale,
                   self.retail, self.names)


def main():
    if not DATA_FILE.exists():
        DATA_FILE.write_text(SAMPLE, encoding="utf-8")
    try:
        names, wholesale, retail = read_data(DATA_FILE)
    except ValueError as error:
        print("Ошибка в файле coffee.txt:", error)
    else:
        show_window(names, wholesale, retail)


def show_window(names, wholesale, retail):
    root = tk.Tk()
    root.title("Лабораторная работа № 8, вариант 17")
    width = int(root.winfo_screenwidth() * 0.8)
    height = int(root.winfo_screenheight() * 0.8)
    root.geometry(f"{width}x{height}")
    CoffeeChart(root, names, wholesale, retail)
    root.mainloop()


if __name__ == "__main__":
    main()
