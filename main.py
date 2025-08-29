import datetime

class Item:
    # Initialize item
    def __init__(self, item_id, name, price, qty):
        self.id = item_id
        self.name = name
        self.price = price
        self.qty = qty
        
    # Get total price of item
    def total(self):
        return self.price * self.qty
    
    
class Cashier:
    # Initialize cashier
    def __init__(self):
        self.cart = []
        self.next_id = 1
        
        
    # Add item to cart
    def add_item(self, name, price, qty):
        item = Item(self.next_id, name, price, qty)
        self.cart.append(item)
        self.next_id += 1
        print(f"Added {qty} x {name} (ID:{item.id})")
        
        
    # View cart items
    def view_cart(self):
        if not self.cart:
            print("Cart is empty")
            return
        print("\n-- Cart Items ---")
        
        for item in self.cart:
            print(f"ID:{item.id} | {item.name} x{item.qty} = {item.total()}")
            
        print("-----------------\n")
        
        
    # Remove item from cart by ID
    def remove_item(self, item_id):
        for item in self.cart:
            if item.id == item_id:
                self.cart.remove(item)
                print(f"Removed {item.name}")
                return
        
        print("Item not found!")
        
        
    # Apply discount
    def apply_discount(self, percent):
        self.discount = percent
        print(f"Discount {percent}% applied")
        
        
    # Checkout and print bill
    def checkout(self):
        if not self.cart:
            print("Cart is empty")
            return
        
        subtotal = sum(item.total() for item in self.cart)
        discount_amount = subtotal * (self.discount / 100)
        total = subtotal - discount_amount
        print("\n======== Receipt =========")
        print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        for item in self.cart:
            print(f"{item.name} x{item.qty} = {item.total()}")
            
        print(f"Subtotal: {subtotal}")
        print(f"Discount: -{discount_amount}")
        print(f"Total: {total}")
        print("==========================\n")
        self.cart.clear()
        self.discount = 0
        
        
# Main program loop
def main():
    cashier = Cashier()
    
    while True:
        print("\n--- Cashier Menu ---")
        print("1. Add Item")
        print("2. View Cart")
        print("3. Remove Item")
        print("4. Apply Discount")
        print("5. Checkout")
        print("6. Exit")
        choice = input("Choose: ")
        
        if choice == '1':
            name = input("Item Name: ")
            try:
                price = float(input("Price: "))
                qty = int(input("Quantity: "))
                cashier.add_item(name, price, qty)
            except ValueError:
                print("Invalid input")
                
        elif choice == '2':
            cashier.view_cart()
            
        elif choice == '3':
            try:
                item_id = int(input("Enter Item ID: "))
                cashier.remove_item(item_id)
            except ValueError:
                print("Invalid ID")
                
        elif choice == "4":
            try:
                percent = float(input("Discount %: "))
                cashier.apply_discount(percent)
            except ValueError:
                print("Invalid percentage")
                
        elif choice == '5':
            cashier.checkout()
            
        elif choice == '6':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()# main.py


