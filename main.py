# main.py

# --- Inventory Module ---
class InventoryManager:
    def __init__(self):
        # Using a dictionary to act as a simple database
        self.products = {
            'P001': {'name': 'Laptop', 'quantity': 50, 'price': 1200},
            'P002': {'name': 'Mouse', 'quantity': 200, 'price': 25}
        }

    def add_product(self, product_id, name, quantity, price):
        if product_id in self.products:
            print(f"Error: Product ID {product_id} already exists.")
            return False
        self.products[product_id] = {'name': name, 'quantity': quantity, 'price': price}
        print(f"Product '{name}' added successfully.")
        return True

    def get_stock_level(self, product_id):
        return self.products.get(product_id, {}).get('quantity', 0)

    def update_stock(self, product_id, quantity_change):
        if product_id in self.products:
            self.products[product_id]['quantity'] += quantity_change
        else:
            print(f"Error: Product ID {product_id} not found.")

    def list_products(self):
        print("\n--- Current Inventory ---")
        for pid, details in self.products.items():
            print(f"ID: {pid}, Name: {details['name']}, Quantity: {details['quantity']}, Price: ${details['price']}")
        print("-------------------------\n")


# --- Sales Module ---
class SalesManager:
    def __init__(self, inventory_manager):
        self.inventory = inventory_manager # Link to the inventory
        self.sales_records = []

    def record_sale(self, product_id, quantity_sold):
        # Check if there is enough stock
        if self.inventory.get_stock_level(product_id) >= quantity_sold:
            self.inventory.update_stock(product_id, -quantity_sold) # Decrease stock
            sale_record = {'product_id': product_id, 'quantity_sold': quantity_sold}
            self.sales_records.append(sale_record)
            print(f"✅ Sale recorded: {quantity_sold} of {product_id}.")
        else:
            print(f"❌ Sale failed: Not enough stock for {product_id}.")

# --- HR Module ---
class HRManager:
    def __init__(self):
        self.employees = {
            'E01': {'name': 'Alice', 'role': 'Manager'},
            'E02': {'name': 'Bob', 'role': 'Sales Rep'}
        }

    def add_employee(self, emp_id, name, role):
        if emp_id in self.employees:
            print(f"Error: Employee ID {emp_id} already exists.")
            return
        self.employees[emp_id] = {'name': name, 'role': role}
        print(f"Employee '{name}' added.")

    def list_employees(self):
        print("\n--- Company Employees ---")
        for eid, details in self.employees.items():
            print(f"ID: {eid}, Name: {details['name']}, Role: {details['role']}")
        print("-------------------------\n")


# --- Main Application Logic ---
def main_menu():
    # Initialize the modules
    inventory = InventoryManager()
    sales = SalesManager(inventory) # Sales needs access to inventory
    hr = HRManager()

    while True:
        print("\n===== Simple ERP System =====")
        print("1. List all products in inventory")
        print("2. Record a new sale")
        print("3. List all employees")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            inventory.list_products()
        elif choice == '2':
            pid = input("Enter Product ID to sell: ")
            try:
                qty = int(input("Enter quantity to sell: "))
                sales.record_sale(pid.upper(), qty)
            except ValueError:
                print("Invalid quantity. Please enter a number.")
        elif choice == '3':
            hr.list_employees()
        elif choice == '4':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the application
if __name__ == "__main__":
    main_menu()