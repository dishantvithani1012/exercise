# Step 1: Import datetime
from datetime import datetime
# Step 2: Define the class
class InventoryManagementSystem:
    """
    A real-world inventory management system using dictionaries, lists,
    sets, and tuples.
    """

    def __init__(self):
        # Dictionary: SKU -> product details
        self.catalog = {}

        # List: chronological transaction and audit history
        self.transaction_history = []

        # Set: unique product categories
        self.categories = set()

        # Set: SKUs that need restocking
        self.low_stock_set = set()

    def add_product(
        self,
        sku: str,
        name: str,
        category: str,
        price: float,
        stock: int,
        reorder_level: int,
        location: tuple,
    ) -> bool:
        """Add a new product to the catalog."""
        sku = sku.upper().strip()

        if sku in self.catalog:
            print(f"[!] Error: SKU '{sku}' already exists.")
            return False

        self.catalog[sku] = {
            "name": name,
            "category": category,
            "price": float(price),
            "stock": int(stock),
            "reorder_level": int(reorder_level),
            "location": location,
        }

        self.categories.add(category)

        if stock <= reorder_level:
            self.low_stock_set.add(sku)

        log_entry = (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sku,
            "NEW_ITEM",
            stock,
            stock,
            f"Added {name} to inventory at location {location}",
        )
        self.transaction_history.append(log_entry)

        return True

    def process_sale(self, sku, quantity):
        prod = self.catalog[sku]

        if prod["stock"] < quantity:
            return False

        prod["stock"] -= quantity

        if prod["stock"] <= prod["reorder_level"]:
            self.low_stock_set.add(sku)

        self.transaction_history.append((
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sku,
            "SALE",
            -quantity,
            prod["stock"],
            "Sold units",
        ))

        return True

    def search_product(self, sku):
        return self.catalog.get(sku.upper().strip())

if __name__ == "__main__":
    inventory = InventoryManagementSystem()

    inventory.add_product(
        "SKU-101",
        "Logitech MX Master 3S",
        "Electronics",
        8999,
        15,
        5,
        ("A-2", 1, 101),
    )

    print("Product:", inventory.search_product("SKU-101"))

    sale_success = inventory.process_sale("SKU-101", 2)
    print("Sale successful:", sale_success)
    print("Remaining stock:", inventory.search_product("SKU-101")["stock"])
    print("Transactions:", inventory.transaction_history)

    '''
    VRS
    '''