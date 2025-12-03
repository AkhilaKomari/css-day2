"""
GROCERY STORE MANAGEMENT SYSTEM
A complete system for managing grocery store operations
Developed for Visual Studio Code
"""

import os
import json
import datetime
import sys
import time
from datetime import datetime, timedelta

# Initialize data files
DATA_DIR = "grocery_data"
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
INVENTORY_FILE = os.path.join(DATA_DIR, "inventory.json")
SALES_FILE = os.path.join(DATA_DIR, "sales.json")
SUPPLIERS_FILE = os.path.join(DATA_DIR, "suppliers.json")
EMPLOYEES_FILE = os.path.join(DATA_DIR, "employees.json")
CUSTOMERS_FILE = os.path.join(DATA_DIR, "customers.json")

# Create data directory if it doesn't exist
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

class GroceryStore:
    def __init__(self):
        """Initialize the grocery store system"""
        self.products = self.load_data(PRODUCTS_FILE, {})
        self.inventory = self.load_data(INVENTORY_FILE, {})
        self.sales = self.load_data(SALES_FILE, [])
        self.suppliers = self.load_data(SUPPLIERS_FILE, {})
        self.employees = self.load_data(EMPLOYEES_FILE, {})
        self.customers = self.load_data(CUSTOMERS_FILE, {})
        
        # Initialize if empty
        if not self.products:
            self.initialize_sample_data()
        
        self.current_sale = []
        self.total_amount = 0.0
    
    def load_data(self, filename, default):
        """Load data from JSON file"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    return json.load(f)
        except:
            pass
        return default
    
    def save_data(self):
        """Save all data to files"""
        try:
            data_files = [
                (PRODUCTS_FILE, self.products),
                (INVENTORY_FILE, self.inventory),
                (SALES_FILE, self.sales),
                (SUPPLIERS_FILE, self.suppliers),
                (EMPLOYEES_FILE, self.employees),
                (CUSTOMERS_FILE, self.customers)
            ]
            
            for filename, data in data_files:
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=4)
            return True
        except:
            return False
    
    def initialize_sample_data(self):
        """Initialize with sample data"""
        print("Initializing with sample data...")
        
        # Sample products
        self.products = {
            "FV001": {"id": "FV001", "name": "Apples", "price": 2.99, "category": "Fruits & Vegetables", "unit": "kg"},
            "FV002": {"id": "FV002", "name": "Bananas", "price": 1.49, "category": "Fruits & Vegetables", "unit": "bunch"},
            "FV003": {"id": "FV003", "name": "Carrots", "price": 0.99, "category": "Fruits & Vegetables", "unit": "kg"},
            "DE001": {"id": "DE001", "name": "Milk", "price": 3.49, "category": "Dairy & Eggs", "unit": "liter"},
            "DE002": {"id": "DE002", "name": "Eggs", "price": 2.99, "category": "Dairy & Eggs", "unit": "dozen"},
            "MP001": {"id": "MP001", "name": "Chicken Breast", "price": 8.99, "category": "Meat & Poultry", "unit": "kg"},
            "BK001": {"id": "BK001", "name": "White Bread", "price": 2.49, "category": "Bakery", "unit": "loaf"},
            "BV001": {"id": "BV001", "name": "Coffee", "price": 5.99, "category": "Beverages", "unit": "250g"},
            "BV002": {"id": "BV002", "name": "Orange Juice", "price": 3.49, "category": "Beverages", "unit": "1 liter"}
        }
        
        # Sample inventory
        self.inventory = {
            "FV001": {"product_id": "FV001", "quantity": 50, "min_quantity": 10, "last_restocked": "2024-01-01"},
            "FV002": {"product_id": "FV002", "quantity": 40, "min_quantity": 10, "last_restocked": "2024-01-01"},
            "FV003": {"product_id": "FV003", "quantity": 30, "min_quantity": 10, "last_restocked": "2024-01-01"},
            "DE001": {"product_id": "DE001", "quantity": 20, "min_quantity": 5, "last_restocked": "2024-01-01"},
            "DE002": {"product_id": "DE002", "quantity": 25, "min_quantity": 5, "last_restocked": "2024-01-01"},
            "MP001": {"product_id": "MP001", "quantity": 15, "min_quantity": 5, "last_restocked": "2024-01-01"},
            "BK001": {"product_id": "BK001", "quantity": 30, "min_quantity": 10, "last_restocked": "2024-01-01"},
            "BV001": {"product_id": "BV001", "quantity": 20, "min_quantity": 5, "last_restocked": "2024-01-01"},
            "BV002": {"product_id": "BV002", "quantity": 25, "min_quantity": 5, "last_restocked": "2024-01-01"}
        }
        
        # Sample customers
        self.customers = {
            "CUST001": {"id": "CUST001", "name": "Alice Johnson", "phone": "555-0101", "email": "alice@email.com", "loyalty_points": 150},
            "CUST002": {"id": "CUST002", "name": "Bob Smith", "phone": "555-0102", "email": "bob@email.com", "loyalty_points": 75}
        }
        
        # Sample employees
        self.employees = {
            "EMP001": {"id": "EMP001", "name": "John Doe", "position": "Manager", "salary": 50000, "phone": "555-0201"},
            "EMP002": {"id": "EMP002", "name": "Jane Smith", "position": "Cashier", "salary": 30000, "phone": "555-0202"}
        }
        
        # Sample suppliers
        self.suppliers = {
            "SUP001": {"id": "SUP001", "name": "Fresh Farms", "contact": "555-0301", "products_supplied": ["FV001", "FV002", "FV003"]},
            "SUP002": {"id": "SUP002", "name": "Dairy Delight", "contact": "555-0302", "products_supplied": ["DE001", "DE002"]}
        }
        
        # Sample sales
        self.sales = [
            {
                "sale_id": "SALE001",
                "date": "2024-01-15",
                "time": "10:30:00",
                "items": [
                    {"product_id": "FV001", "name": "Apples", "quantity": 2, "price": 2.99, "total": 5.98},
                    {"product_id": "DE001", "name": "Milk", "quantity": 1, "price": 3.49, "total": 3.49}
                ],
                "total_amount": 9.47,
                "customer_id": "CUST001",
                "payment_method": "Cash"
            },
            {
                "sale_id": "SALE002",
                "date": "2024-01-15",
                "time": "14:15:00",
                "items": [
                    {"product_id": "BK001", "name": "White Bread", "quantity": 1, "price": 2.49, "total": 2.49},
                    {"product_id": "BV002", "name": "Orange Juice", "quantity": 2, "price": 3.49, "total": 6.98}
                ],
                "total_amount": 9.47,
                "customer_id": "CUST002",
                "payment_method": "Card"
            }
        ]
        
        self.save_data()
        print("✅ Sample data initialized successfully!")
        time.sleep(1)
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self, title):
        """Display a formatted header"""
        print("\n" + "="*60)
        print(f"{title:^60}")
        print("="*60)
    
    def wait_for_key(self):
        """Wait for user to press Enter"""
        input("\nPress Enter to continue...")
    
    # ==================== PRODUCT MANAGEMENT ====================
    
    def manage_products(self):
        """Product management menu"""
        while True:
            self.clear_screen()
            self.display_header("PRODUCT MANAGEMENT")
            print("1. Add New Product")
            print("2. View All Products")
            print("3. Search Product")
            print("4. Update Product")
            print("5. Delete Product")
            print("6. View by Category")
            print("7. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == "1":
                self.add_product()
            elif choice == "2":
                self.view_all_products()
            elif choice == "3":
                self.search_product()
            elif choice == "4":
                self.update_product()
            elif choice == "5":
                self.delete_product()
            elif choice == "6":
                self.view_products_by_category()
            elif choice == "7":
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()
    
    def add_product(self):
        """Add a new product"""
        self.clear_screen()
        self.display_header("ADD NEW PRODUCT")
        
        # Generate product ID
        product_id = input("Enter Product ID (or press Enter to auto-generate): ")
        if not product_id:
            # Generate ID based on last product
            if self.products:
                last_id = max(self.products.keys())
                prefix = last_id[:2]
                num = int(last_id[2:]) + 1
                product_id = f"{prefix}{num:03d}"
            else:
                product_id = "PD001"
        
        if product_id in self.products:
            print(f"❌ Product ID {product_id} already exists!")
            self.wait_for_key()
            return
        
        name = input("Enter Product Name: ")
        if not name:
            print("❌ Product name cannot be empty!")
            self.wait_for_key()
            return
        
        try:
            price = float(input("Enter Price: $"))
            category = input("Enter Category: ")
            unit = input("Enter Unit (kg, liter, piece, etc.): ")
            
            # Add to products
            self.products[product_id] = {
                "id": product_id,
                "name": name,
                "price": price,
                "category": category,
                "unit": unit
            }
            
            # Add to inventory
            self.inventory[product_id] = {
                "product_id": product_id,
                "name": name,
                "quantity": 0,
                "min_quantity": 10,
                "last_restocked": datetime.now().strftime("%Y-%m-%d")
            }
            
            self.save_data()
            print(f"✅ Product '{name}' added successfully!")
            
        except ValueError:
            print("❌ Invalid price entered!")
        
        self.wait_for_key()
    
    def view_all_products(self):
        """View all products"""
        self.clear_screen()
        self.display_header("ALL PRODUCTS")
        
        if not self.products:
            print("No products found!")
            self.wait_for_key()
            return
        
        print(f"{'ID':<10} {'Name':<20} {'Price':<10} {'Category':<20} {'Unit':<10}")
        print("-" * 70)
        
        for product_id, product in self.products.items():
            print(f"{product_id:<10} {product['name']:<20} ${product['price']:<9.2f} {product['category']:<20} {product['unit']:<10}")
        
        print(f"\nTotal Products: {len(self.products)}")
        self.wait_for_key()
    
    def search_product(self):
        """Search for a product"""
        self.clear_screen()
        self.display_header("SEARCH PRODUCT")
        
        search_term = input("Enter product name or ID to search: ").lower()
        
        results = []
        for product_id, product in self.products.items():
            if (search_term in product_id.lower() or 
                search_term in product['name'].lower() or
                search_term in product['category'].lower()):
                results.append((product_id, product))
        
        if not results:
            print("❌ No products found!")
            self.wait_for_key()
            return
        
        print(f"\nFound {len(results)} product(s):")
        print(f"{'ID':<10} {'Name':<20} {'Price':<10} {'Category':<20}")
        print("-" * 60)
        
        for product_id, product in results:
            print(f"{product_id:<10} {product['name']:<20} ${product['price']:<9.2f} {product['category']:<20}")
        
        self.wait_for_key()
    
    def update_product(self):
        """Update product information"""
        self.clear_screen()
        self.display_header("UPDATE PRODUCT")
        
        product_id = input("Enter Product ID to update: ")
        
        if product_id not in self.products:
            print("❌ Product not found!")
            self.wait_for_key()
            return
        
        product = self.products[product_id]
        print(f"\nCurrent details for {product['name']}:")
        print(f"1. Name: {product['name']}")
        print(f"2. Price: ${product['price']}")
        print(f"3. Category: {product['category']}")
        print(f"4. Unit: {product['unit']}")
        
        print("\nWhat would you like to update?")
        print("1. Name")
        print("2. Price")
        print("3. Category")
        print("4. Unit")
        print("5. All fields")
        print("6. Cancel")
        
        choice = input("\nEnter choice (1-6): ")
        
        if choice == "6":
            return
        
        try:
            if choice == "1" or choice == "5":
                new_name = input(f"Enter new name [{product['name']}]: ")
                if new_name:
                    product['name'] = new_name
            
            if choice == "2" or choice == "5":
                new_price = input(f"Enter new price [${product['price']}]: ")
                if new_price:
                    product['price'] = float(new_price)
            
            if choice == "3" or choice == "5":
                new_category = input(f"Enter new category [{product['category']}]: ")
                if new_category:
                    product['category'] = new_category
            
            if choice == "4" or choice == "5":
                new_unit = input(f"Enter new unit [{product['unit']}]: ")
                if new_unit:
                    product['unit'] = new_unit
            
            # Update inventory name if changed
            if 'name' in product and product_id in self.inventory:
                self.inventory[product_id]['name'] = product['name']
            
            self.save_data()
            print("✅ Product updated successfully!")
            
        except ValueError:
            print("❌ Invalid input!")
        
        self.wait_for_key()
    
    def delete_product(self):
        """Delete a product"""
        self.clear_screen()
        self.display_header("DELETE PRODUCT")
        
        product_id = input("Enter Product ID to delete: ")
        
        if product_id not in self.products:
            print("❌ Product not found!")
            self.wait_for_key()
            return
        
        product_name = self.products[product_id]['name']
        
        confirm = input(f"Are you sure you want to delete '{product_name}'? (yes/no): ").lower()
        
        if confirm == 'yes':
            # Check if product has inventory
            if product_id in self.inventory and self.inventory[product_id]['quantity'] > 0:
                print("❌ Cannot delete product with existing inventory!")
                self.wait_for_key()
                return
            
            # Remove from products and inventory
            del self.products[product_id]
            if product_id in self.inventory:
                del self.inventory[product_id]
            
            self.save_data()
            print(f"✅ Product '{product_name}' deleted successfully!")
        
        self.wait_for_key()
    
    def view_products_by_category(self):
        """View products grouped by category"""
        self.clear_screen()
        self.display_header("PRODUCTS BY CATEGORY")
        
        # Group products by category
        categories = {}
        for product in self.products.values():
            category = product['category']
            if category not in categories:
                categories[category] = []
            categories[category].append(product)
        
        if not categories:
            print("No products found!")
            self.wait_for_key()
            return
        
        for category, products in categories.items():
            print(f"\n📁 {category.upper()}:")
            print("-" * 40)
            for product in products:
                print(f"  {product['id']}: {product['name']} - ${product['price']:.2f}/{product['unit']}")
        
        print(f"\nTotal Categories: {len(categories)}")
        print(f"Total Products: {len(self.products)}")
        self.wait_for_key()
    
    # ==================== INVENTORY MANAGEMENT ====================
    
    def manage_inventory(self):
        """Inventory management menu"""
        while True:
            self.clear_screen()
            self.display_header("INVENTORY MANAGEMENT")
            print("1. View Current Inventory")
            print("2. Update Stock Quantity")
            print("3. Restock Products")
            print("4. Low Stock Alerts")
            print("5. View Inventory History")
            print("6. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-6): ")
            
            if choice == "1":
                self.view_inventory()
            elif choice == "2":
                self.update_stock()
            elif choice == "3":
                self.restock_products()
            elif choice == "4":
                self.low_stock_alerts()
            elif choice == "5":
                self.view_inventory_history()
            elif choice == "6":
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()
    
    def view_inventory(self):
        """View current inventory"""
        self.clear_screen()
        self.display_header("CURRENT INVENTORY")
        
        if not self.inventory:
            print("No inventory data found!")
            self.wait_for_key()
            return
        
        print(f"{'Product ID':<12} {'Product Name':<20} {'Quantity':<12} {'Min Qty':<10} {'Status':<15}")
        print("-" * 70)
        
        for item in self.inventory.values():
            quantity = item['quantity']
            min_qty = item['min_quantity']
            
            if quantity == 0:
                status = "OUT OF STOCK"
            elif quantity <= min_qty:
                status = "LOW STOCK"
            else:
                status = "IN STOCK"
            
            print(f"{item['product_id']:<12} {item['name']:<20} {quantity:<12} {min_qty:<10} {status:<15}")
        
        self.wait_for_key()
    
    def update_stock(self):
        """Update stock quantity"""
        self.clear_screen()
        self.display_header("UPDATE STOCK")
        
        product_id = input("Enter Product ID: ")
        
        if product_id not in self.inventory:
            print("❌ Product not found in inventory!")
            self.wait_for_key()
            return
        
        item = self.inventory[product_id]
        print(f"\nCurrent stock for {item['name']}: {item['quantity']}")
        
        try:
            new_quantity = int(input("Enter new quantity: "))
            if new_quantity < 0:
                print("❌ Quantity cannot be negative!")
                self.wait_for_key()
                return
            
            item['quantity'] = new_quantity
            self.save_data()
            print("✅ Stock updated successfully!")
            
        except ValueError:
            print("❌ Invalid quantity!")
        
        self.wait_for_key()
    
    def restock_products(self):
        """Restock products from suppliers"""
        self.clear_screen()
        self.display_header("RESTOCK PRODUCTS")
        
        # Show low stock items
        low_stock_items = []
        for item in self.inventory.values():
            if item['quantity'] <= item['min_quantity']:
                low_stock_items.append(item)
        
        if not low_stock_items:
            print("✅ All products have sufficient stock!")
            self.wait_for_key()
            return
        
        print("Low stock items:")
        print(f"{'Product ID':<12} {'Product Name':<20} {'Current':<10} {'Required':<10}")
        print("-" * 55)
        
        for item in low_stock_items:
            required = item['min_quantity'] * 2  # Restock to 2x min quantity
            print(f"{item['product_id']:<12} {item['name']:<20} {item['quantity']:<10} {required:<10}")
        
        print("\nRestock options:")
        print("1. Restock all low stock items")
        print("2. Restock specific item")
        print("3. Cancel")
        
        choice = input("\nEnter choice (1-3): ")
        
        if choice == "1":
            for item in low_stock_items:
                item['quantity'] = item['min_quantity'] * 2
                item['last_restocked'] = datetime.now().strftime("%Y-%m-%d")
            self.save_data()
            print("✅ All low stock items restocked!")
            
        elif choice == "2":
            product_id = input("Enter Product ID to restock: ")
            if product_id in self.inventory:
                try:
                    quantity = int(input("Enter restock quantity: "))
                    self.inventory[product_id]['quantity'] += quantity
                    self.inventory[product_id]['last_restocked'] = datetime.now().strftime("%Y-%m-%d")
                    self.save_data()
                    print("✅ Product restocked successfully!")
                except ValueError:
                    print("❌ Invalid quantity!")
            else:
                print("❌ Product not found!")
        
        self.wait_for_key()
    
    def low_stock_alerts(self):
        """Show low stock alerts"""
        self.clear_screen()
        self.display_header("LOW STOCK ALERTS")
        
        low_stock_count = 0
        out_of_stock_count = 0
        
        print("⚠️ LOW STOCK ITEMS:")
        print("-" * 55)
        
        for item in self.inventory.values():
            if item['quantity'] == 0:
                print(f"❌ {item['name']} - OUT OF STOCK")
                out_of_stock_count += 1
            elif item['quantity'] <= item['min_quantity']:
                print(f"⚠️  {item['name']} - Only {item['quantity']} left (min: {item['min_quantity']})")
                low_stock_count += 1
        
        if low_stock_count == 0 and out_of_stock_count == 0:
            print("✅ All products have sufficient stock!")
        else:
            print(f"\nTotal alerts: {low_stock_count + out_of_stock_count}")
            print(f"Low stock: {low_stock_count}")
            print(f"Out of stock: {out_of_stock_count}")
        
        self.wait_for_key()
    
    def view_inventory_history(self):
        """View inventory restocking history"""
        self.clear_screen()
        self.display_header("INVENTORY HISTORY")
        
        if not self.inventory:
            print("No inventory data found!")
            self.wait_for_key()
            return
        
        print(f"{'Product ID':<12} {'Product Name':<20} {'Last Restocked':<15} {'Current Stock':<12}")
        print("-" * 60)
        
        for item in self.inventory.values():
            print(f"{item['product_id']:<12} {item['name']:<20} {item.get('last_restocked', 'N/A'):<15} {item['quantity']:<12}")
        
        self.wait_for_key()
    
    # ==================== SALES & BILLING ====================
    
    def manage_sales(self):
        """Sales and billing management"""
        while True:
            self.clear_screen()
            self.display_header("SALES & BILLING")
            print("1. New Sale")
            print("2. View Sales History")
            print("3. Search Sales")
            print("4. Today's Sales Report")
            print("5. Generate Bill")
            print("6. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-6): ")
            
            if choice == "1":
                self.new_sale()
            elif choice == "2":
                self.view_sales_history()
            elif choice == "3":
                self.search_sales()
            elif choice == "4":
                self.todays_sales_report()
            elif choice == "5":
                self.generate_bill()
            elif choice == "6":
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()
    
    def new_sale(self):
        """Process a new sale"""
        self.clear_screen()
        self.display_header("NEW SALE")
        
        self.current_sale = []
        self.total_amount = 0.0
        
        while True:
            print("\nCurrent Sale Items:")
            if not self.current_sale:
                print("  No items added yet")
            else:
                for item in self.current_sale:
                    print(f"  {item['name']} x{item['quantity']} = ${item['total']:.2f}")
                print(f"Total: ${self.total_amount:.2f}")
            
            print("\nOptions:")
            print("1. Add Item")
            print("2. Remove Item")
            print("3. Checkout")
            print("4. Cancel Sale")
            
            choice = input("\nEnter choice (1-4): ")
            
            if choice == "1":
                self.add_item_to_sale()
            elif choice == "2":
                self.remove_item_from_sale()
            elif choice == "3":
                self.checkout_sale()
                break
            elif choice == "4":
                print("❌ Sale cancelled!")
                self.current_sale = []
                self.wait_for_key()
                break
    
    def add_item_to_sale(self):
        """Add item to current sale"""
        product_id = input("\nEnter Product ID: ")
        
        if product_id not in self.products:
            print("❌ Product not found!")
            return
        
        if product_id not in self.inventory or self.inventory[product_id]['quantity'] <= 0:
            print("❌ Product out of stock!")
            return
        
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("❌ Quantity must be positive!")
                return
            
            if quantity > self.inventory[product_id]['quantity']:
                print(f"❌ Only {self.inventory[product_id]['quantity']} available!")
                return
            
            product = self.products[product_id]
            item_total = product['price'] * quantity
            
            # Add to current sale
            sale_item = {
                'product_id': product_id,
                'name': product['name'],
                'quantity': quantity,
                'price': product['price'],
                'total': item_total
            }
            
            # Check if item already in sale
            for item in self.current_sale:
                if item['product_id'] == product_id:
                    item['quantity'] += quantity
                    item['total'] += item_total
                    break
            else:
                self.current_sale.append(sale_item)
            
            # Update total
            self.total_amount += item_total
            
            print(f"✅ Added {quantity} x {product['name']} = ${item_total:.2f}")
            
        except ValueError:
            print("❌ Invalid quantity!")
    
    def remove_item_from_sale(self):
        """Remove item from current sale"""
        if not self.current_sale:
            print("❌ No items in sale!")
            return
        
        print("\nCurrent items:")
        for i, item in enumerate(self.current_sale, 1):
            print(f"{i}. {item['name']} x{item['quantity']}")
        
        try:
            item_num = int(input("\nEnter item number to remove: "))
            if 1 <= item_num <= len(self.current_sale):
                removed_item = self.current_sale[item_num - 1]
                self.total_amount -= removed_item['total']
                del self.current_sale[item_num - 1]
                print(f"✅ Removed {removed_item['name']}")
            else:
                print("❌ Invalid item number!")
        except ValueError:
            print("❌ Invalid input!")
    
    def checkout_sale(self):
        """Complete the sale"""
        if not self.current_sale:
            print("❌ No items to checkout!")
            self.wait_for_key()
            return
        
        # Display bill
        self.clear_screen()
        self.display_header("CHECKOUT")
        
        print("SALE BILL")
        print("-" * 40)
        for item in self.current_sale:
            print(f"{item['name']:<20} x{item['quantity']:<5} @${item['price']:<6.2f} = ${item['total']:.2f}")
        
        print("-" * 40)
        print(f"TOTAL: ${self.total_amount:.2f}")
        
        # Get payment method
        print("\nPayment Methods:")
        print("1. Cash")
        print("2. Card")
        print("3. UPI")
        
        payment_choice = input("\nSelect payment method (1-3): ")
        payment_methods = {1: "Cash", 2: "Card", 3: "UPI"}
        payment_method = payment_methods.get(int(payment_choice), "Cash")
        
        # Get customer (optional)
        customer_id = input("\nEnter Customer ID (or press Enter to skip): ")
        if customer_id and customer_id in self.customers:
            # Add loyalty points
            points = int(self.total_amount)  # 1 point per dollar
            self.customers[customer_id]['loyalty_points'] += points
            print(f"✅ Added {points} loyalty points!")
        else:
            customer_id = None
        
        # Create sale record
        sale_id = f"SALE{len(self.sales) + 1:03d}"
        sale_record = {
            "sale_id": sale_id,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S"),
            "items": self.current_sale.copy(),
            "total_amount": self.total_amount,
            "customer_id": customer_id,
            "payment_method": payment_method
        }
        
        # Update inventory
        for item in self.current_sale:
            if item['product_id'] in self.inventory:
                self.inventory[item['product_id']]['quantity'] -= item['quantity']
        
        # Add to sales history
        self.sales.append(sale_record)
        self.save_data()
        
        print(f"\n✅ Sale completed! Sale ID: {sale_id}")
        print(f"💰 Total: ${self.total_amount:.2f}")
        print(f"💳 Payment: {payment_method}")
        
        # Ask for receipt
        receipt = input("\nPrint receipt? (yes/no): ").lower()
        if receipt == 'yes':
            self.print_receipt(sale_record)
        
        # Reset current sale
        self.current_sale = []
        self.total_amount = 0.0
        
        self.wait_for_key()
    
    def print_receipt(self, sale_record):
        """Print a receipt for the sale"""
        print("\n" + "=" * 40)
        print("           GROCERY STORE")
        print("        123 Main Street")
        print("        (555) 123-4567")
        print("=" * 40)
        print(f"Date: {sale_record['date']}")
        print(f"Time: {sale_record['time']}")
        print(f"Sale ID: {sale_record['sale_id']}")
        print("-" * 40)
        
        for item in sale_record['items']:
            print(f"{item['name'][:18]:<18} x{item['quantity']:<3} ${item['total']:>7.2f}")
        
        print("-" * 40)
        print(f"TOTAL: ${sale_record['total_amount']:>26.2f}")
        print(f"Payment: {sale_record['payment_method']:>23}")
        print("=" * 40)
        print("       THANK YOU FOR SHOPPING!")
        print("=" * 40)
    
    def view_sales_history(self):
        """View all sales history"""
        self.clear_screen()
        self.display_header("SALES HISTORY")
        
        if not self.sales:
            print("No sales records found!")
            self.wait_for_key()
            return
        
        print(f"{'Sale ID':<10} {'Date':<12} {'Time':<10} {'Items':<10} {'Total':<10} {'Payment':<10}")
        print("-" * 65)
        
        for sale in self.sales[-20:]:  # Show last 20 sales
            item_count = len(sale['items'])
            print(f"{sale['sale_id']:<10} {sale['date']:<12} {sale['time']:<10} {item_count:<10} ${sale['total_amount']:<9.2f} {sale['payment_method']:<10}")
        
        print(f"\nTotal Sales: {len(self.sales)}")
        self.wait_for_key()
    
    def search_sales(self):
        """Search sales records"""
        self.clear_screen()
        self.display_header("SEARCH SALES")
        
        print("Search by:")
        print("1. Sale ID")
        print("2. Date")
        print("3. Customer ID")
        print("4. Payment Method")
        
        choice = input("\nEnter choice (1-4): ")
        search_term = input("Enter search term: ").lower()
        
        results = []
        for sale in self.sales:
            match = False
            
            if choice == "1" and search_term in sale['sale_id'].lower():
                match = True
            elif choice == "2" and search_term in sale['date']:
                match = True
            elif choice == "3" and sale.get('customer_id') and search_term in sale['customer_id'].lower():
                match = True
            elif choice == "4" and search_term in sale['payment_method'].lower():
                match = True
            
            if match:
                results.append(sale)
        
        if not results:
            print("❌ No sales found!")
            self.wait_for_key()
            return
        
        print(f"\nFound {len(results)} sale(s):")
        for sale in results:
            print(f"\nSale ID: {sale['sale_id']}")
            print(f"Date: {sale['date']} {sale['time']}")
            print(f"Total: ${sale['total_amount']:.2f}")
            print(f"Payment: {sale['payment_method']}")
            if sale.get('customer_id'):
                print(f"Customer: {sale['customer_id']}")
        
        self.wait_for_key()
    
    def todays_sales_report(self):
        """Show today's sales report"""
        self.clear_screen()
        self.display_header("TODAY'S SALES REPORT")
        
        today = datetime.now().strftime("%Y-%m-%d")
        todays_sales = [s for s in self.sales if s['date'] == today]
        
        if not todays_sales:
            print(f"No sales today ({today})")
            self.wait_for_key()
            return
        
        total_sales = len(todays_sales)
        total_revenue = sum(s['total_amount'] for s in todays_sales)
        
        print(f"Date: {today}")
        print(f"Total Sales: {total_sales}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Average Sale: ${total_revenue/total_sales:.2f}" if total_sales > 0 else "Average Sale: $0.00")
        
        # Payment method breakdown
        payment_counts = {}
        for sale in todays_sales:
            method = sale['payment_method']
            payment_counts[method] = payment_counts.get(method, 0) + 1
        
        print("\nPayment Methods:")
        for method, count in payment_counts.items():
            print(f"  {method}: {count} sales")
        
        # Top selling items
        item_sales = {}
        for sale in todays_sales:
            for item in sale['items']:
                name = item['name']
                item_sales[name] = item_sales.get(name, 0) + item['quantity']
        
        if item_sales:
            print("\nTop Selling Items:")
            for item, qty in sorted(item_sales.items(), key=lambda x: x[1], reverse=True)[:5]:
                print(f"  {item}: {qty} sold")
        
        self.wait_for_key()
    
    def generate_bill(self):
        """Generate a bill for a specific sale"""
        self.clear_screen()
        self.display_header("GENERATE BILL")
        
        sale_id = input("Enter Sale ID: ")
        
        sale = None
        for s in self.sales:
            if s['sale_id'] == sale_id:
                sale = s
                break
        
        if not sale:
            print("❌ Sale not found!")
            self.wait_for_key()
            return
        
        self.print_receipt(sale)
        self.wait_for_key()
    
    # ==================== CUSTOMER MANAGEMENT ====================
    
    def manage_customers(self):
        """Customer management menu"""
        while True:
            self.clear_screen()
            self.display_header("CUSTOMER MANAGEMENT")
            print("1. Add New Customer")
            print("2. View All Customers")
            print("3. Search Customer")
            print("4. Update Customer")
            print("5. Delete Customer")
            print("6. View Customer Purchase History")
            print("7. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == "1":
                self.add_customer()
            elif choice == "2":
                self.view_all_customers()
            elif choice == "3":
                self.search_customer()
            elif choice == "4":
                self.update_customer()
            elif choice == "5":
                self.delete_customer()
            elif choice == "6":
                self.view_customer_history()
            elif choice == "7":
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()
    
    def add_customer(self):
        """Add a new customer"""
        self.clear_screen()
        self.display_header("ADD NEW CUSTOMER")
        
        customer_id = input("Enter Customer ID (or press Enter to auto-generate): ")
        if not customer_id:
            customer_id = f"CUST{len(self.customers) + 1:03d}"
        
        if customer_id in self.customers:
            print(f"❌ Customer ID {customer_id} already exists!")
            self.wait_for_key()
            return
        
        name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        
        self.customers[customer_id] = {
            "id": customer_id,
            "name": name,
            "phone": phone,
            "email": email,
            "loyalty_points": 0,
            "join_date": datetime.now().strftime("%Y-%m-%d")
        }
        
        self.save_data()
        print(f"✅ Customer '{name}' added successfully!")
        self.wait_for_key()
    
    def view_all_customers(self):
        """View all customers"""
        self.clear_screen()
        self.display_header("ALL CUSTOMERS")
        
        if not self.customers:
            print("No customers found!")
            self.wait_for_key()
            return
        
        print(f"{'Customer ID':<12} {'Name':<20} {'Phone':<15} {'Email':<20} {'Points':<10}")
        print("-" * 80)
        
        for customer in self.customers.values():
            print(f"{customer['id']:<12} {customer['name']:<20} {customer['phone']:<15} {customer['email']:<20} {customer['loyalty_points']:<10}")
        
        print(f"\nTotal Customers: {len(self.customers)}")
        self.wait_for_key()
    
    def search_customer(self):
        """Search for a customer"""
        self.clear_screen()
        self.display_header("SEARCH CUSTOMER")
        
        search_term = input("Enter customer name, ID, phone, or email to search: ").lower()
        
        results = []
        for customer in self.customers.values():
            if (search_term in customer['id'].lower() or
                search_term in customer['name'].lower() or
                search_term in customer['phone'].lower() or
                search_term in customer['email'].lower()):
                results.append(customer)
        
        if not results:
            print("❌ No customers found!")
            self.wait_for_key()
            return
        
        print(f"\nFound {len(results)} customer(s):")
        for customer in results:
            print(f"\nID: {customer['id']}")
            print(f"Name: {customer['name']}")
            print(f"Phone: {customer['phone']}")
            print(f"Email: {customer['email']}")
            print(f"Loyalty Points: {customer['loyalty_points']}")
            print("-" * 30)
        
        self.wait_for_key()
    
    def update_customer(self):
        """Update customer information"""
        self.clear_screen()
        self.display_header("UPDATE CUSTOMER")
        
        customer_id = input("Enter Customer ID: ")
        
        if customer_id not in self.customers:
            print("❌ Customer not found!")
            self.wait_for_key()
            return
        
        customer = self.customers[customer_id]
        print(f"\nCurrent details for {customer['name']}:")
        print(f"1. Name: {customer['name']}")
        print(f"2. Phone: {customer['phone']}")
        print(f"3. Email: {customer['email']}")
        print(f"4. Loyalty Points: {customer['loyalty_points']}")
        
        print("\nWhat would you like to update?")
        print("1. Name")
        print("2. Phone")
        print("3. Email")
        print("4. Loyalty Points")
        print("5. All fields")
        print("6. Cancel")
        
        choice = input("\nEnter choice (1-6): ")
        
        if choice == "6":
            return
        
        if choice == "1" or choice == "5":
            new_name = input(f"Enter new name [{customer['name']}]: ")
            if new_name:
                customer['name'] = new_name
        
        if choice == "2" or choice == "5":
            new_phone = input(f"Enter new phone [{customer['phone']}]: ")
            if new_phone:
                customer['phone'] = new_phone
        
        if choice == "3" or choice == "5":
            new_email = input(f"Enter new email [{customer['email']}]: ")
            if new_email:
                customer['email'] = new_email
        
        if choice == "4" or choice == "5":
            try:
                new_points = int(input(f"Enter new loyalty points [{customer['loyalty_points']}]: "))
                customer['loyalty_points'] = new_points
            except ValueError:
                print("❌ Invalid points!")
        
        self.save_data()
        print("✅ Customer updated successfully!")
        self.wait_for_key()
    
    def delete_customer(self):
        """Delete a customer"""
        self.clear_screen()
        self.display_header("DELETE CUSTOMER")
        
        customer_id = input("Enter Customer ID to delete: ")
        
        if customer_id not in self.customers:
            print("❌ Customer not found!")
            self.wait_for_key()
            return
        
        customer_name = self.customers[customer_id]['name']
        
        # Check if customer has purchase history
        has_purchases = any(s.get('customer_id') == customer_id for s in self.sales)
        
        if has_purchases:
            print(f"⚠️  Customer '{customer_name}' has purchase history!")
            confirm = input("Delete anyway? (yes/no): ").lower()
            if confirm != 'yes':
                print("❌ Deletion cancelled!")
                self.wait_for_key()
                return
        
        del self.customers[customer_id]
        self.save_data()
        print(f"✅ Customer '{customer_name}' deleted successfully!")
        self.wait_for_key()
    
    def view_customer_history(self):
        """View customer purchase history"""
        self.clear_screen()
        self.display_header("CUSTOMER PURCHASE HISTORY")
        
        customer_id = input("Enter Customer ID: ")
        
        if customer_id not in self.customers:
            print(" Customer not found!")
            self.wait_for_key()
            return
        
        customer = self.customers[customer_id]
        customer_sales = [s for s in self.sales if s.get('customer_id') == customer_id]
        
        print(f"\nCustomer: {customer['name']}")
        print(f"Loyalty Points: {customer['loyalty_points']}")
        
        if not customer_sales:
            print("\nNo purchase history found!")
            self.wait_for_key()
            return
        
        print(f"\nPurchase History ({len(customer_sales)} sales):")
        print("-" * 60)
        
        total_spent = 0
        for sale in customer_sales:
            print(f"\nSale ID: {sale['sale_id']}")
            print(f"Date: {sale['date']} {sale['time']}")
            print(f"Total: ${sale['total_amount']:.2f}")
            print(f"Payment: {sale['payment_method']}")
            total_spent += sale['total_amount']
        
        print(f"\nTotal Spent: ${total_spent:.2f}")
        print(f"Average Purchase: ${total_spent/len(customer_sales):.2f}" if customer_sales else "Average: $0.00")
        
        self.wait_for_key()
    
    # ==================== SUPPLIER MANAGEMENT ====================
    
    def manage_suppliers(self):
        """Supplier management menu"""
        while True:
            self.clear_screen()
            self.display_header("SUPPLIER MANAGEMENT")
            print("1. Add New Supplier")
            print("2. View All Suppliers")
            print("3. Search Supplier")
            print("4. Update Supplier")
            print("5. Delete Supplier")
            print("6. View Supplier Products")
            print("7. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == "1":
                self.add_supplier()
            elif choice == "2":
                self.view_all_suppliers()
            elif choice == "3":
                self.search_supplier()
            elif choice == "4":
                self.update_supplier()
            elif choice == "5":
                self.delete_supplier()
            elif choice == "6":
                self.view_supplier_products()
            elif choice == "7":
                break
            else:
                print(" Invalid choice!")
                self.wait_for_key()
    
    def add_supplier(self):
        """Add a new supplier"""
        self.clear_screen()
        self.display_header("ADD NEW SUPPLIER")
        
        supplier_id = input("Enter Supplier ID (or press Enter to auto-generate): ")
        if not supplier_id:
            supplier_id = f"SUP{len(self.suppliers) + 1:03d}"
        
        if supplier_id in self.suppliers:
            print(f" Supplier ID {supplier_id} already exists!")
            self.wait_for_key()
            return
        
        name = input("Enter Supplier Name: ")
        contact = input("Enter Contact Person: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        
        self.suppliers[supplier_id] = {
            "id": supplier_id,
            "name": name,
            "contact": contact,
            "phone": phone,
            "email": email,
            "products_supplied": []
        }
        
        self.save_data()
        print(f"✅ Supplier '{name}' added successfully!")
        self.wait_for_key()
    
    def view_all_suppliers(self):
        """View all suppliers"""
        self.clear_screen()
        self.display_header("ALL SUPPLIERS")
        
        if not self.suppliers:
            print("No suppliers found!")
            self.wait_for_key()
            return
        
        print(f"{'Supplier ID':<12} {'Name':<20} {'Contact':<15} {'Phone':<15} {'Products':<10}")
        print("-" * 75)
        
        for supplier in self.suppliers.values():
            product_count = len(supplier.get('products_supplied', []))
            print(f"{supplier['id']:<12} {supplier['name']:<20} {supplier['contact']:<15} {supplier['phone']:<15} {product_count:<10}")
        
        print(f"\nTotal Suppliers: {len(self.suppliers)}")
        self.wait_for_key()
    
    def search_supplier(self):
        """Search for a supplier"""
        self.clear_screen()
        self.display_header("SEARCH SUPPLIER")
        
        search_term = input("Enter supplier name, ID, or contact to search: ").lower()
        
        results = []
        for supplier in self.suppliers.values():
            if (search_term in supplier['id'].lower() or
                search_term in supplier['name'].lower() or
                search_term in supplier['contact'].lower()):
                results.append(supplier)
        
        if not results:
            print(" No suppliers found!")
            self.wait_for_key()
            return
        
        print(f"\nFound {len(results)} supplier(s):")
        for supplier in results:
            print(f"\nID: {supplier['id']}")
            print(f"Name: {supplier['name']}")
            print(f"Contact: {supplier['contact']}")
            print(f"Phone: {supplier['phone']}")
            print(f"Email: {supplier['email']}")
            print(f"Products Supplied: {len(supplier.get('products_supplied', []))}")
        
        self.wait_for_key()
    
    def update_supplier(self):
        """Update supplier information"""
        self.clear_screen()
        self.display_header("UPDATE SUPPLIER")
        
        supplier_id = input("Enter Supplier ID: ")
        
        if supplier_id not in self.suppliers:
            print(" Supplier not found!")
            self.wait_for_key()
            return
        
        supplier = self.suppliers[supplier_id]
        print(f"\nCurrent details for {supplier['name']}:")
        print(f"1. Name: {supplier['name']}")
        print(f"2. Contact: {supplier['contact']}")
        print(f"3. Phone: {supplier['phone']}")
        print(f"4. Email: {supplier['email']}")
        
        print("\nWhat would you like to update?")
        print("1. Name")
        print("2. Contact")
        print("3. Phone")
        print("4. Email")
        print("5. Manage Products Supplied")
        print("6. Cancel")
        
        choice = input("\nEnter choice (1-6): ")
        
        if choice == "6":
            return
        
        if choice == "1":
            new_name = input(f"Enter new name [{supplier['name']}]: ")
            if new_name:
                supplier['name'] = new_name
        
        elif choice == "2":
            new_contact = input(f"Enter new contact [{supplier['contact']}]: ")
            if new_contact:
                supplier['contact'] = new_contact
        
        elif choice == "3":
            new_phone = input(f"Enter new phone [{supplier['phone']}]: ")
            if new_phone:
                supplier['phone'] = new_phone
        
        elif choice == "4":
            new_email = input(f"Enter new email [{supplier['email']}]: ")
            if new_email:
                supplier['email'] = new_email
        
        elif choice == "5":
            self.manage_supplier_products(supplier_id)
            self.wait_for_key()
            return
        
        self.save_data()
        print("✅ Supplier updated successfully!")
        self.wait_for_key()
    
    def manage_supplier_products(self, supplier_id):
        """Manage products supplied by a supplier"""
        supplier = self.suppliers[supplier_id]
        
        print(f"\nCurrent products supplied by {supplier['name']}:")
        if 'products_supplied' in supplier and supplier['products_supplied']:
            for product_id in supplier['products_supplied']:
                product_name = self.products.get(product_id, {}).get('name', 'Unknown')
                print(f"  {product_id}: {product_name}")
        else:
            print("  No products assigned")
        
        print("\nOptions:")
        print("1. Add Product")
        print("2. Remove Product")
        
        choice = input("\nEnter choice (1-2): ")
        
        if choice == "1":
            product_id = input("Enter Product ID to add: ")
            if product_id in self.products:
                if 'products_supplied' not in supplier:
                    supplier['products_supplied'] = []
                if product_id not in supplier['products_supplied']:
                    supplier['products_supplied'].append(product_id)
                    print(f"✅ Product {product_id} added to supplier!")
                else:
                    print("⚠️  Product already assigned to this supplier!")
            else:
                print("Product not found!")
        
        elif choice == "2":
            product_id = input("Enter Product ID to remove: ")
            if 'products_supplied' in supplier and product_id in supplier['products_supplied']:
                supplier['products_supplied'].remove(product_id)
                print(f"✅ Product {product_id} removed from supplier!")
            else:
                print(" Product not found in supplier's list!")
    
    def delete_supplier(self):
        """Delete a supplier"""
        self.clear_screen()
        self.display_header("DELETE SUPPLIER")
        
        supplier_id = input("Enter Supplier ID to delete: ")
        
        if supplier_id not in self.suppliers:
            print("❌ Supplier not found!")
            self.wait_for_key()
            return
        
        supplier_name = self.suppliers[supplier_id]['name']
        
        # Check if supplier has products assigned
        if 'products_supplied' in self.suppliers[supplier_id] and self.suppliers[supplier_id]['products_supplied']:
            print(f"⚠️  Supplier '{supplier_name}' has products assigned!")
            confirm = input("Delete anyway? (yes/no): ").lower()
            if confirm != 'yes':
                print("❌ Deletion cancelled!")
                self.wait_for_key()
                return
        
        del self.suppliers[supplier_id]
        self.save_data()
        print(f"✅ Supplier '{supplier_name}' deleted successfully!")
        self.wait_for_key()
    
    def view_supplier_products(self):
        """View products supplied by a supplier"""
        self.clear_screen()
        self.display_header("SUPPLIER PRODUCTS")
        
        supplier_id = input("Enter Supplier ID: ")
        
        if supplier_id not in self.suppliers:
            print("❌ Supplier not found!")
            self.wait_for_key()
            return
        
        supplier = self.suppliers[supplier_id]
        print(f"\nSupplier: {supplier['name']}")
        print(f"Contact: {supplier['contact']}")
        print(f"Phone: {supplier['phone']}")
        
        if 'products_supplied' in supplier and supplier['products_supplied']:
            print(f"\nProducts Supplied ({len(supplier['products_supplied'])}):")
            print("-" * 50)
            
            for product_id in supplier['products_supplied']:
                if product_id in self.products:
                    product = self.products[product_id]
                    inv_qty = self.inventory.get(product_id, {}).get('quantity', 0)
                    print(f"{product_id}: {product['name']} - ${product['price']:.2f} (Stock: {inv_qty})")
                else:
                    print(f"{product_id}: [Product not found]")
        else:
            print("\nNo products assigned to this supplier.")
        
        self.wait_for_key()
    
    # ==================== EMPLOYEE MANAGEMENT ====================
    
    def manage_employees(self):
        """Employee management menu"""
        while True:
            self.clear_screen()
            self.display_header("EMPLOYEE MANAGEMENT")
            print("1. Add New Employee")
            print("2. View All Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Calculate Payroll")
            print("7. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.view_all_employees()
            elif choice == "3":
                self.search_employee()
            elif choice == "4":
                self.update_employee()
            elif choice == "5":
                self.delete_employee()
            elif choice == "6":
                self.calculate_payroll()
            elif choice == "7":
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()
    
    def add_employee(self):
        """Add a new employee"""
        self.clear_screen()
        self.display_header("ADD NEW EMPLOYEE")
        
        employee_id = input("Enter Employee ID (or press Enter to auto-generate): ")
        if not employee_id:
            employee_id = f"EMP{len(self.employees) + 1:03d}"
        
        if employee_id in self.employees:
            print(f"❌ Employee ID {employee_id} already exists!")
            self.wait_for_key()
            return
        
        name = input("Enter Employee Name: ")
        position = input("Enter Position: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        
        try:
            salary = float(input("Enter Monthly Salary: $"))
        except ValueError:
            print("❌ Invalid salary!")
            self.wait_for_key()
            return
        
        self.employees[employee_id] = {
            "id": employee_id,
            "name": name,
            "position": position,
            "phone": phone,
            "email": email,
            "salary": salary,
            "hire_date": datetime.now().strftime("%Y-%m-%d")
        }
        
        self.save_data()
        print(f"✅ Employee '{name}' added successfully!")
        self.wait_for_key()
    
    def view_all_employees(self):
        """View all employees"""
        self.clear_screen()
        self.display_header("ALL EMPLOYEES")
        
        if not self.employees:
            print("No employees found!")
            self.wait_for_key()
            return
        
        print(f"{'Employee ID':<12} {'Name':<20} {'Position':<15} {'Phone':<15} {'Salary':<10}")
        print("-" * 75)
        
        for employee in self.employees.values():
            print(f"{employee['id']:<12} {employee['name']:<20} {employee['position']:<15} {employee['phone']:<15} ${employee['salary']:<9.2f}")
        
        total_salary = sum(emp['salary'] for emp in self.employees.values())
        print(f"\nTotal Employees: {len(self.employees)}")
        print(f"Total Monthly Salary: ${total_salary:.2f}")
        
        self.wait_for_key()
    
    def search_employee(self):
        """Search for an employee"""
        self.clear_screen()
        self.display_header("SEARCH EMPLOYEE")
        
        search_term = input("Enter employee name, ID, or position to search: ").lower()
        
        results = []
        for employee in self.employees.values():
            if (search_term in employee['id'].lower() or
                search_term in employee['name'].lower() or
                search_term in employee['position'].lower()):
                results.append(employee)
        
        if not results:
            print("❌ No employees found!")
            self.wait_for_key()
            return
        
        print(f"\nFound {len(results)} employee(s):")
        for employee in results:
            print(f"\nID: {employee['id']}")
            print(f"Name: {employee['name']}")
            print(f"Position: {employee['position']}")
            print(f"Phone: {employee['phone']}")
            print(f"Email: {employee['email']}")
            print(f"Salary: ${employee['salary']:.2f}")
        
        self.wait_for_key()
    
    def update_employee(self):
        """Update employee information"""
        self.clear_screen()
        self.display_header("UPDATE EMPLOYEE")
        
        employee_id = input("Enter Employee ID: ")
        
        if employee_id not in self.employees:
            print("❌ Employee not found!")
            self.wait_for_key()
            return
        
        employee = self.employees[employee_id]
        print(f"\nCurrent details for {employee['name']}:")
        print(f"1. Name: {employee['name']}")
        print(f"2. Position: {employee['position']}")
        print(f"3. Phone: {employee['phone']}")
        print(f"4. Email: {employee['email']}")
        print(f"5. Salary: ${employee['salary']:.2f}")
        
        print("\nWhat would you like to update?")
        print("1. Name")
        print("2. Position")
        print("3. Phone")
        print("4. Email")
        print("5. Salary")
        print("6. Cancel")
        
        choice = input("\nEnter choice (1-6): ")
        
        if choice == "6":
            return
        
        if choice == "1":
            new_name = input(f"Enter new name [{employee['name']}]: ")
            if new_name:
                employee['name'] = new_name
        
        elif choice == "2":
            new_position = input(f"Enter new position [{employee['position']}]: ")
            if new_position:
                employee['position'] = new_position
        
        elif choice == "3":
            new_phone = input(f"Enter new phone [{employee['phone']}]: ")
            if new_phone:
                employee['phone'] = new_phone
        
        elif choice == "4":
            new_email = input(f"Enter new email [{employee['email']}]: ")
            if new_email:
                employee['email'] = new_email
        
        elif choice == "5":
            try:
                new_salary = float(input(f"Enter new salary [${employee['salary']:.2f}]: "))
                employee['salary'] = new_salary
            except ValueError:
                print("❌ Invalid salary!")
        
        self.save_data()
        print("✅ Employee updated successfully!")
        self.wait_for_key()
    
    def delete_employee(self):
        """Delete an employee"""
        self.clear_screen()
        self.display_header("DELETE EMPLOYEE")
        
        employee_id = input("Enter Employee ID to delete: ")
        
        if employee_id not in self.employees:
            print("❌ Employee not found!")
            self.wait_for_key()
            return
        
        employee_name = self.employees[employee_id]['name']
        
        confirm = input(f"Are you sure you want to delete '{employee_name}'? (yes/no): ").lower()
        
        if confirm == 'yes':
            del self.employees[employee_id]
            self.save_data()
            print(f"✅ Employee '{employee_name}' deleted successfully!")
        
        self.wait_for_key()
    
    def calculate_payroll(self):
        """Calculate payroll for employees"""
        self.clear_screen()
        self.display_header("PAYROLL CALCULATION")
        
        if not self.employees:
            print("No employees found!")
            self.wait_for_key()
            return
        
        print(f"{'Employee ID':<12} {'Name':<20} {'Position':<15} {'Salary':<15}")
        print("-" * 65)
        
        total_payroll = 0
        for employee in self.employees.values():
            print(f"{employee['id']:<12} {employee['name']:<20} {employee['position']:<15} ${employee['salary']:<14.2f}")
            total_payroll += employee['salary']
        
        print("-" * 65)
        print(f"{'TOTAL PAYROLL':<47} ${total_payroll:.2f}")
        
        print("\nPayroll Options:")
        print("1. Generate Payroll Report")
        print("2. Calculate Annual Payroll")
        print("3. Back")
        
        choice = input("\nEnter choice (1-3): ")
        
        if choice == "1":
            filename = f"payroll_report_{datetime.now().strftime('%Y%m%d')}.txt"
            with open(filename, 'w') as f:
                f.write("PAYROLL REPORT\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d')}\n")
                f.write("=" * 50 + "\n")
                for employee in self.employees.values():
                    f.write(f"{employee['id']}\t{employee['name']}\t{employee['position']}\t${employee['salary']:.2f}\n")
                f.write("=" * 50 + "\n")
                f.write(f"Total Payroll: ${total_payroll:.2f}\n")
            print(f"✅ Payroll report saved as {filename}")
        
        elif choice == "2":
            annual_payroll = total_payroll * 12
            print(f"\nAnnual Payroll: ${annual_payroll:.2f}")
        
        self.wait_for_key()
    
    # ==================== REPORTS & ANALYTICS ====================
    
    def show_reports(self):
        """Reports and analytics menu"""
        while True:
            self.clear_screen()
            self.display_header("REPORTS & ANALYTICS")
            print("1. Sales Report")
            print("2. Inventory Report")
            print("3. Financial Summary")
            print("4. Customer Analytics")
            print("5. Product Performance")
            print("6. Export Data")
            print("7. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-7): ")
            
            if choice == "1":
                self.sales_report()
            elif choice == "2":
                self.inventory_report()
            elif choice == "3":
                self.financial_summary()
            elif choice == "4":
                self.customer_analytics()
            elif choice == "5":
                self.product_performance()
            elif choice == "6":
                self.export_data()
            elif choice == "7":
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()
    
    def sales_report(self):
        """Generate sales report"""
        self.clear_screen()
        self.display_header("SALES REPORT")
        
        if not self.sales:
            print("No sales data available!")
            self.wait_for_key()
            return
        
        # Date range selection
        print("Select date range:")
        print("1. Today")
        print("2. Last 7 days")
        print("3. This month")
        print("4. All time")
        print("5. Custom range")
        
        choice = input("\nEnter choice (1-5): ")
        
        today = datetime.now()
        start_date = None
        end_date = today
        
        if choice == "1":
            start_date = today
        elif choice == "2":
            start_date = today - timedelta(days=7)
        elif choice == "3":
            start_date = datetime(today.year, today.month, 1)
        elif choice == "4":
            start_date = None
        elif choice == "5":
            start_str = input("Enter start date (YYYY-MM-DD): ")
            end_str = input("Enter end date (YYYY-MM-DD): ")
            try:
                start_date = datetime.strptime(start_str, "%Y-%m-%d")
                end_date = datetime.strptime(end_str, "%Y-%m-%d")
            except:
                print("❌ Invalid date format!")
                self.wait_for_key()
                return
        else:
            print("❌ Invalid choice!")
            self.wait_for_key()
            return
        
        # Filter sales
        filtered_sales = []
        for sale in self.sales:
            sale_date = datetime.strptime(sale['date'], "%Y-%m-%d")
            if start_date is None or (start_date <= sale_date <= end_date):
                filtered_sales.append(sale)
        
        if not filtered_sales:
            print("No sales in the selected period!")
            self.wait_for_key()
            return
        
        # Calculate statistics
        total_sales = len(filtered_sales)
        total_revenue = sum(s['total_amount'] for s in filtered_sales)
        avg_sale = total_revenue / total_sales if total_sales > 0 else 0
        
        # Payment methods
        payment_counts = {}
        for sale in filtered_sales:
            method = sale['payment_method']
            payment_counts[method] = payment_counts.get(method, 0) + 1
        
        # Display report
        print(f"\n📊 SALES REPORT")
        if start_date:
            print(f"Period: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
        else:
            print("Period: All time")
        
        print(f"Total Sales: {total_sales}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Average Sale: ${avg_sale:.2f}")
        
        print("\nPayment Methods:")
        for method, count in payment_counts.items():
            percentage = (count / total_sales) * 100
            print(f"  {method}: {count} sales ({percentage:.1f}%)")
        
        # Top products
        product_sales = {}
        for sale in filtered_sales:
            for item in sale['items']:
                name = item['name']
                product_sales[name] = product_sales.get(name, 0) + item['quantity']
        
        if product_sales:
            print("\n🏆 Top Selling Products:")
            for product, qty in sorted(product_sales.items(), key=lambda x: x[1], reverse=True)[:5]:
                revenue = sum(item['total'] for sale in filtered_sales for item in sale['items'] if item['name'] == product)
                print(f"  {product}: {qty} units sold (${revenue:.2f})")
        
        self.wait_for_key()
    
    def inventory_report(self):
        """Generate inventory report"""
        self.clear_screen()
        self.display_header("INVENTORY REPORT")
        
        if not self.inventory:
            print("No inventory data available!")
            self.wait_for_key()
            return
        
        # Calculate statistics
        total_items = len(self.inventory)
        total_value = 0
        low_stock_count = 0
        out_of_stock_count = 0
        
        for item in self.inventory.values():
            product = self.products.get(item['product_id'], {})
            price = product.get('price', 0)
            value = price * item['quantity']
            total_value += value
            
            if item['quantity'] == 0:
                out_of_stock_count += 1
            elif item['quantity'] <= item['min_quantity']:
                low_stock_count += 1
        
        print(f"📦 INVENTORY REPORT")
        print(f"Total Products: {total_items}")
        print(f"Total Inventory Value: ${total_value:.2f}")
        print(f"Low Stock Items: {low_stock_count}")
        print(f"Out of Stock Items: {out_of_stock_count}")
        
        # Show low stock items
        if low_stock_count > 0 or out_of_stock_count > 0:
            print("\n⚠️  STOCK ALERTS:")
            for item in self.inventory.values():
                if item['quantity'] == 0:
                    print(f"  ❌ {item['name']}: OUT OF STOCK")
                elif item['quantity'] <= item['min_quantity']:
                    print(f"  ⚠️  {item['name']}: Only {item['quantity']} left (min: {item['min_quantity']})")
        
        # Most valuable inventory items
        print("\n💰 HIGHEST VALUE ITEMS:")
        inventory_values = []
        for item in self.inventory.values():
            product = self.products.get(item['product_id'], {})
            price = product.get('price', 0)
            value = price * item['quantity']
            inventory_values.append((item['name'], value, item['quantity']))
        
        for name, value, qty in sorted(inventory_values, key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {name}: ${value:.2f} ({qty} units)")
        
        self.wait_for_key()
    
    def financial_summary(self):
        """Generate financial summary"""
        self.clear_screen()
        self.display_header("FINANCIAL SUMMARY")
        
        # Sales revenue
        total_revenue = sum(sale['total_amount'] for sale in self.sales)
        
        # Inventory value
        inventory_value = 0
        for item in self.inventory.values():
            product = self.products.get(item['product_id'], {})
            price = product.get('price', 0)
            inventory_value += price * item['quantity']
        
        # Employee costs
        total_salary = sum(emp['salary'] for emp in self.employees.values())
        monthly_salary = total_salary
        
        # Calculate profit (simplified)
        # Assuming 70% profit margin
        cogs = total_revenue * 0.3  # Cost of goods sold
        gross_profit = total_revenue - cogs
        net_profit = gross_profit - monthly_salary
        
        print("💰 FINANCIAL SUMMARY")
        print("=" * 40)
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Cost of Goods Sold: ${cogs:.2f}")
        print(f"Gross Profit: ${gross_profit:.2f}")
        print(f"Employee Costs: ${monthly_salary:.2f}")
        print(f"Net Profit: ${net_profit:.2f}")
        print("=" * 40)
        print(f"Inventory Value: ${inventory_value:.2f}")
        print(f"Total Customers: {len(self.customers)}")
        print(f"Total Employees: {len(self.employees)}")
        
        # Profitability metrics
        if total_revenue > 0:
            gross_margin = (gross_profit / total_revenue) * 100
            net_margin = (net_profit / total_revenue) * 100
            print(f"\n📈 PROFITABILITY METRICS:")
            print(f"Gross Margin: {gross_margin:.1f}%")
            print(f"Net Margin: {net_margin:.1f}%")
        
        self.wait_for_key()
    
    def customer_analytics(self):
        """Generate customer analytics"""
        self.clear_screen()
        self.display_header("CUSTOMER ANALYTICS")
        
        if not self.customers:
            print("No customer data available!")
            self.wait_for_key()
            return
        
        total_customers = len(self.customers)
        
        # Calculate customers with purchases
        customers_with_purchases = set()
        total_spent_all = 0
        
        for sale in self.sales:
            if sale.get('customer_id'):
                customers_with_purchases.add(sale['customer_id'])
                total_spent_all += sale['total_amount']
        
        active_customers = len(customers_with_purchases)
        inactive_customers = total_customers - active_customers
        
        # Calculate average spending
        avg_spending = total_spent_all / active_customers if active_customers > 0 else 0
        
        # Loyalty points distribution
        total_points = sum(cust['loyalty_points'] for cust in self.customers.values())
        avg_points = total_points / total_customers if total_customers > 0 else 0
        
        print("👥 CUSTOMER ANALYTICS")
        print("=" * 40)
        print(f"Total Customers: {total_customers}")
        print(f"Active Customers: {active_customers}")
        print(f"Inactive Customers: {inactive_customers}")
        print(f"Customer Activity Rate: {(active_customers/total_customers*100):.1f}%" if total_customers > 0 else "Customer Activity Rate: 0%")
        print(f"\n💰 SPENDING ANALYSIS:")
        print(f"Total Customer Spending: ${total_spent_all:.2f}")
        print(f"Average Customer Spending: ${avg_spending:.2f}")
        print(f"\n🎯 LOYALTY PROGRAM:")
        print(f"Total Loyalty Points: {total_points}")
        print(f"Average Points per Customer: {avg_points:.1f}")
        
        # Top customers by spending
        customer_spending = {}
        for sale in self.sales:
            if sale.get('customer_id'):
                cust_id = sale['customer_id']
                customer_spending[cust_id] = customer_spending.get(cust_id, 0) + sale['total_amount']
        
        if customer_spending:
            print(f"\n🏆 TOP CUSTOMERS:")
            for cust_id, spent in sorted(customer_spending.items(), key=lambda x: x[1], reverse=True)[:5]:
                cust_name = self.customers.get(cust_id, {}).get('name', 'Unknown')
                points = self.customers.get(cust_id, {}).get('loyalty_points', 0)
                print(f"  {cust_name}: ${spent:.2f} spent, {points} points")
        
        self.wait_for_key()
    
    def product_performance(self):
        """Generate product performance report"""
        self.clear_screen()
        self.display_header("PRODUCT PERFORMANCE")
        
        if not self.products or not self.sales:
            print("No product or sales data available!")
            self.wait_for_key()
            return
        
        # Calculate product sales
        product_sales = {}
        product_revenue = {}
        
        for sale in self.sales:
            for item in sale['items']:
                product_id = item['product_id']
                product_name = item['name']
                quantity = item['quantity']
                revenue = item['total']
                
                if product_id not in product_sales:
                    product_sales[product_id] = {"name": product_name, "quantity": 0, "revenue": 0}
                
                product_sales[product_id]["quantity"] += quantity
                product_sales[product_id]["revenue"] += revenue
        
        if not product_sales:
            print("No product sales data!")
            self.wait_for_key()
            return
        
        # Sort by revenue
        sorted_products = sorted(product_sales.items(), key=lambda x: x[1]["revenue"], reverse=True)
        
        print("📊 PRODUCT PERFORMANCE REPORT")
        print("=" * 70)
        print(f"{'Product':<20} {'Units Sold':<15} {'Revenue':<15} {'Avg Price':<15}")
        print("-" * 70)
        
        total_units = 0
        total_revenue = 0
        
        for product_id, data in sorted_products[:20]:  # Show top 20
            avg_price = data["revenue"] / data["quantity"] if data["quantity"] > 0 else 0
            print(f"{data['name'][:19]:<20} {data['quantity']:<15} ${data['revenue']:<14.2f} ${avg_price:<14.2f}")
            
            total_units += data["quantity"]
            total_revenue += data["revenue"]
        
        print("-" * 70)
        print(f"{'TOTAL':<20} {total_units:<15} ${total_revenue:<14.2f}")
        
        # Best and worst performers
        if len(sorted_products) >= 2:
            best = sorted_products[0]
            worst = sorted_products[-1]
            
            print(f"\n🏆 BEST PERFORMER: {best[1]['name']}")
            print(f"   Units Sold: {best[1]['quantity']}")
            print(f"   Revenue: ${best[1]['revenue']:.2f}")
            
            print(f"\n📉 NEEDS ATTENTION: {worst[1]['name']}")
            print(f"   Units Sold: {worst[1]['quantity']}")
            print(f"   Revenue: ${worst[1]['revenue']:.2f}")
        
        self.wait_for_key()
    
    def export_data(self):
        """Export data to files"""
        self.clear_screen()
        self.display_header("EXPORT DATA")
        
        print("Select data to export:")
        print("1. All Data")
        print("2. Products")
        print("3. Inventory")
        print("4. Sales")
        print("5. Customers")
        print("6. Employees")
        print("7. Suppliers")
        print("8. Back")
        
        choice = input("\nEnter choice (1-8): ")
        
        if choice == "8":
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        try:
            if choice == "1":
                # Export all data
                filename = f"grocery_export_{timestamp}.json"
                all_data = {
                    "products": self.products,
                    "inventory": self.inventory,
                    "sales": self.sales,
                    "customers": self.customers,
                    "employees": self.employees,
                    "suppliers": self.suppliers
                }
                with open(filename, 'w') as f:
                    json.dump(all_data, f, indent=4)
                print(f"✅ All data exported to {filename}")
            
            elif choice == "2":
                filename = f"products_{timestamp}.json"
                with open(filename, 'w') as f:
                    json.dump(self.products, f, indent=4)
                print(f"✅ Products exported to {filename}")
            
            elif choice == "3":
                filename = f"inventory_{timestamp}.json"
                with open(filename, 'w') as f:
                    json.dump(self.inventory, f, indent=4)
                print(f"✅ Inventory exported to {filename}")
            
            elif choice == "4":
                filename = f"sales_{timestamp}.json"
                with open(filename, 'w') as f:
                    json.dump(self.sales, f, indent=4)
                print(f"✅ Sales exported to {filename}")
            
            elif choice == "5":
                filename = f"customers_{timestamp}.json"
                with open(filename, 'w') as f:
                    json.dump(self.customers, f, indent=4)
                print(f"✅ Customers exported to {filename}")
            
            elif choice == "6":
                filename = f"employees_{timestamp}.json"
                with open(filename, 'w') as f:
                    json.dump(self.employees, f, indent=4)
                print(f"✅ Employees exported to {filename}")
            
            elif choice == "7":
                filename = f"suppliers_{timestamp}.json"
                with open(filename, 'w') as f:
                    json.dump(self.suppliers, f, indent=4)
                print(f"✅ Suppliers exported to {filename}")
            
            else:
                print("❌ Invalid choice!")
        
        except Exception as e:
            print(f"❌ Error exporting data: {e}")
        
        self.wait_for_key()
    
    # ==================== MAIN MENU ====================
    
    def main_menu(self):
        """Main menu of the grocery store system"""
        while True:
            self.clear_screen()
            self.display_header("GROCERY STORE MANAGEMENT SYSTEM")
            print("📦  1. Product Management")
            print("📊  2. Inventory Management")
            print("💰  3. Sales & Billing")
            print("👥  4. Customer Management")
            print("🏢  5. Supplier Management")
            print("👨‍💼 6. Employee Management")
            print("📈  7. Reports & Analytics")
            print("💾  8. Save Data")
            print("📥  9. Load Data")
            print("❌ 10. Exit")
            
            # Show quick stats
            print("\n" + "-" * 40)
            print(f"📊 Quick Stats:")
            print(f"   Products: {len(self.products)}")
            print(f"   Customers: {len(self.customers)}")
            print(f"   Employees: {len(self.employees)}")
            print(f"   Today's Date: {datetime.now().strftime('%Y-%m-%d')}")
            print("-" * 40)
            
            choice = input("\nEnter your choice (1-10): ")
            
            if choice == "1":
                self.manage_products()
            elif choice == "2":
                self.manage_inventory()
            elif choice == "3":
                self.manage_sales()
            elif choice == "4":
                self.manage_customers()
            elif choice == "5":
                self.manage_suppliers()
            elif choice == "6":
                self.manage_employees()
            elif choice == "7":
                self.show_reports()
            elif choice == "8":
                if self.save_data():
                    print("✅ Data saved successfully!")
                else:
                    print("❌ Error saving data!")
                self.wait_for_key()
            elif choice == "9":
                # Reload data from files
                self.products = self.load_data(PRODUCTS_FILE, {})
                self.inventory = self.load_data(INVENTORY_FILE, {})
                self.sales = self.load_data(SALES_FILE, [])
                self.suppliers = self.load_data(SUPPLIERS_FILE, {})
                self.employees = self.load_data(EMPLOYEES_FILE, {})
                self.customers = self.load_data(CUSTOMERS_FILE, {})
                print("✅ Data loaded successfully!")
                self.wait_for_key()
            elif choice == "10":
                # Save before exit
                self.save_data()
                print("\n" + "="*60)
                print("Thank you for using Grocery Store Management System!")
                print("="*60)
                time.sleep(1)
                break
            else:
                print("❌ Invalid choice!")
                self.wait_for_key()

# ==================== MAIN EXECUTION ====================

def main():
    """Main function to run the grocery store system"""
    print("\n" + "="*60)
    print("       GROCERY STORE MANAGEMENT SYSTEM")
    print("              Version 1.0")
    print("="*60)
    print("Loading...")
    time.sleep(1)
    
    # Create store instance
    store = GroceryStore()
    
    # Start the system
    store.main_menu()

if __name__ == "__main__":
    main()