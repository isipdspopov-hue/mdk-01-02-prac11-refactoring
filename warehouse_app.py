import tkinter as tk
from tkinter import messagebox

# Класс для представления товара
class Product:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def update_quantity(self, amount):
        """Обновляет количество товара"""
        self.quantity += amount

# Класс для управления складом
class Warehouse:
    def __init__(self):
        self.products = []

    def add_product(self, name, quantity, price):
        """Добавляет новый товар на склад"""
        product = Product(name, quantity, price)
        self.products.append(product)

    def list_products(self):
        """Возвращает список товаров на складе"""
        product_list = []
        for product in self.products:
            product_list.append(f"{product.name}, количество: {product.quantity}, цена: {product.price} руб.")
        return "\n".join(product_list)

    def remove_product(self, name):
        """Удаляет товар со склада по имени"""
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                return "Товар удален."

        return "Товар не найден."

    def update_product_quantity(self, name, amount):
        """Обновляет количество товара"""
        for product in self.products:
            if product.name == name:
                product.update_quantity(amount)
                return "Количество обновлено."

        return "Товар не найден."

    def total_inventory_value(self):
        """Возвращает общую стоимость товаров на складе"""
        total_value = 0
        for product in self.products:
            total_value += product.price * product.quantity
        return total_value

# Графический интерфейс
class WarehouseApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Управление складом")
        self.warehouse = Warehouse()

        # Поля для ввода данных
        self.name_entry = tk.Entry(master)
        self.name_entry.pack()
        self.name_entry.insert(0, "Название товара")

        self.quantity_entry = tk.Entry(master)
        self.quantity_entry.pack()
        self.quantity_entry.insert(0, "Количество")

        self.price_entry = tk.Entry(master)
        self.price_entry.pack()
        self.price_entry.insert(0, "Цена")

        # Кнопка для добавления товара
        self.add_button = tk.Button(master, text="Добавить товар", command=self.add_product)
        self.add_button.pack()

        # Кнопка для отображения товаров
        self.list_button = tk.Button(master, text="Показать товары", command=self.show_products)
        self.list_button.pack()

        # Кнопка для удаления товара
        self.remove_button = tk.Button(master, text="Удалить товар", command=self.remove_product)
        self.remove_button.pack()

        # Кнопка для обновления количества товара
        self.update_button = tk.Button(master, text="Обновить количество", command=self.update_product)
        self.update_button.pack()

        # Текстовое поле для отображения списка товаров
        self.product_display = tk.Text(master, height=10, width=50)
        self.product_display.pack()

    def add_product(self):
        """Добавляет товар на склад через GUI"""
        name = self.name_entry.get()
        quantity = int(self.quantity_entry.get())
        price = float(self.price_entry.get())
        self.warehouse.add_product(name, quantity, price)
        messagebox.showinfo("Информация", "Товар добавлен.")

    def show_products(self):
        """Отображает все товары на складе через GUI"""
        products = self.warehouse.list_products()
        self.product_display.delete(1.0, tk.END)
        if products:
            self.product_display.insert(tk.END, products)
        else:
            self.product_display.insert(tk.END, "Нет товаров на складе.")

    def remove_product(self):
        """Удаляет товар со склада через GUI"""
        name = self.name_entry.get()
        result = self.warehouse.remove_product(name)
        messagebox.showinfo("Информация", result)

    def update_product(self):
        """Обновляет количество товара на складе через GUI"""
        name = self.name_entry.get()
        amount = int(self.quantity_entry.get())
        result = self.warehouse.update_product_quantity(name, amount)
        messagebox.showinfo("Информация", result)

# Главная функция для запуска приложения
def main():
    root = tk.Tk()
    app = WarehouseApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()