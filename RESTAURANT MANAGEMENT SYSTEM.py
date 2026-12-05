import tkinter as tk
from tkinter import messagebox, ttk

class restaurantordermanagement:
    #initializing the application
    def __init__(self,root):
        self.root = root
        self.root.title("RESTAURANT MANAGEMENT APP")
        #a dictionary to srore the menu items
        self.menu_items = {
            "FRIES" : 3,
            "BURGER": 3,
            "SHAKE":2,
            "PIZZA MEAL": 4,
            "LUNCH MEAL":3,
        }
        self.exchange_rate = 276 #exchange rate for currency conversion
        self.setup_background(root)#set the background image
        #create a frame to hold image
        frame = ttk.Frame(root)
        frame.place(relx = 0.5,rely = 0.5,anchor =tk.CENTER)

        #HEADING LABEL
        ttk.Label(
            frame,
            text = "RESTAURANT ORDER MANAGEMENT",
            font =("Arial",20,"bold")
        ).grid(row = 0,columnspan=3,padx = 10,pady=10)
        self.menu_labels = {}
        self.menu_quantities = {}


        for i,(item,price) in enumerate(self.menu_items.items(),start = 1):
            label= ttk.Label(
                frame,
                text = f"{item}(${price}):",
                font = ("Arial",12)
            )
            label.grid(row=i,column = 0,padx= 10,pady=10)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame,width=5)
            quantity_entry.grid(row=i,column = 1,padx = 10,pady=10)
            self.menu_quantities[item] = quantity_entry
            #currency sellection
        self.currency_var = tk.StringVar()
        ttk.Label(
            frame,
            text = "CURRENCY",
            font = ("Arial",12)
        ).grid(
            row = len(self.menu_items) + 1,
            column = 0,
            padx = 10,
            pady = 5
        )

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state = "readonly",
            width = 18,
            values = ("USD","PKR")
        )
        currency_dropdown.grid(
            row = len(self.menu_items) +1,
            column = 1,
            padx=10,
            pady = 5
        )
        currency_dropdown.current(0)
        self.currency_var.trace("w",self.update_menu_prices)

        order_button = ttk.Button(
            frame,
            text = "place order",
            command= self.place_order
        )
        order_button.grid(
            row=len(self.menu_items)+2,
            columnspan=3,
            padx = 10,
            pady = 10
        )
    def setup_background(self,root):
        bg_width , bg_height = 800,600
        canvas = tk.Canvas(root,width=bg_width,height=bg_height)
        canvas.pack()

        origional_image = tk.PhotoImage(file="restaurant pic.PNG")
        backgroung_image = origional_image.subsample(
            origional_image.width()//bg_width,
            origional_image.height()//bg_height
        )
        canvas.create_image(0,0,anchor=tk.NW,image=backgroung_image)
        canvas.image = backgroung_image

    def update_menu_prices(self,*args):
        currency = self.currency_var.get()
        symbol = "Rs" if currency == "PKR" else "$"
        rate = self.exchange_rate if currency == "PKR" else 1

        for item,label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text = f"{item}({symbol}{price}):")

    def place_order(self):
        total_amount = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "Rs" if currency == "PKR" else "$"
        rate = self.exchange_rate if currency == "PKR" else 1

        for item,entry in self.menu_quantities.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
                price = self.menu_items[item] * rate
                cost = price * quantity
                total_amount += cost

                if quantity > 0:
                    order_summary += f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n"
            if total_amount > 0:
                order_summary += f"\nTotal Amount: {symbol}{total_amount}"
                messagebox.showinfo("Order Summary",order_summary)
            else:
                messagebox.showerror("ERROR","PLEASE ENTER QUANTITY FOR ATLEAST ONE ITEM")
if __name__ == "__main__":
    root = tk.Tk()
    app = restaurantordermanagement(root)
    root.geometry("800x600")
    root.mainloop()#start the gui loop