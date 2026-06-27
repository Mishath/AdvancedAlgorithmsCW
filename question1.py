import time
import random


class Medicine:
    """
    Entity class representing a pharmacy product.
    Encapsulates structural item data with type safety.
    """

    def __init__(self, product_id: str, name: str, category: str, price: float, stock: int):
        self.product_id = product_id  # Unique key for hashing
        self.name = name
        self.category = category  # e.g., Tablets, Syrup, Supplements
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"[{self.product_id}] {self.name} ({self.category}) | Price: RM{self.price:.2f} | Stock: {self.stock}"


class LinearProbingHashTable:
    """
    Custom Hash Table implementing Open Addressing with Linear Probing.
    Designed for maximum code reusability and explicit collision transparency.
    """

    def __init__(self, capacity: int = 20):
        self.capacity = capacity
        self.buckets = [None] * self.capacity
        self.size = 0

    def _hash_function(self, key: str) -> int:
        """Computes structural slot index using standard polynomial rolling hash concept."""
        hash_value = 0
        for char in key:
            hash_value = (hash_value * 31 + ord(char)) % self.capacity
        return hash_value

    def insert(self, medicine: Medicine) -> bool:
        """Inserts a Medicine entity object using a linear search probing cycle."""
        if self.size >= self.capacity:
            print("Error: Hash Table is full (Max Capacity reached).")
            return False

        key = medicine.product_id
        index = self._hash_function(key)
        initial_index = index

        while self.buckets[index] is not None:
            # Handle key updates if the unique item ID already exists
            if self.buckets[index].product_id == key:
                self.buckets[index] = medicine
                return True

            # Linear probe step
            index = (index + 1) % self.capacity

            # Traversal guard loop
            if index == initial_index:
                return False

        self.buckets[index] = medicine
        self.size += 1
        return True

    def search(self, key: str) -> Medicine or None:
        """Retrieves a Medicine entity object based on its primary key identifier."""
        index = self._hash_function(key)
        initial_index = index

        while self.buckets[index] is not None:
            if self.buckets[index].product_id == key:
                return self.buckets[index]

            index = (index + 1) % self.capacity
            if index == initial_index:
                break

        return None

    def display_table(self):
        """Prints physical memory allocation blocks for documentation visibility."""
        print("\n=== PHYSICAL HASH TABLE ALLOCATION DATA ===")
        for i in range(self.capacity):
            if self.buckets[i] is None:
                print(f"Slot {i}: [EMPTY]")
            else:
                print(f"Slot {i}: {self.buckets[i]}")
        print("============================================\n")


# Benchmark Verification Engine
def run_performance_comparison():
    print("\n--- Running Benchmark Experiment: Hash Table vs 1D Array ---")

    # Initialize structures with matched experimental constraints
    test_capacity = 2000
    hash_table = LinearProbingHashTable(capacity=test_capacity)
    array_list = []

    # Populate match records
    sample_categories = ["Tablets", "Syrup", "Supplements", "Ointment"]
    existing_keys = []

    for i in range(1200):
        med_id = f"MED{10000 + i}"
        medicine = Medicine(
            product_id=med_id,
            name=f"PharmaDrug-{i}",
            category=random.choice(sample_categories),
            price=round(random.uniform(5.0, 150.0), 2),
            stock=random.randint(10, 500)
        )
        hash_table.insert(medicine)
        array_list.append(medicine)
        existing_keys.append(med_id)

    non_existing_keys = [f"NON{i}" for i in range(500)]
    search_keys = existing_keys[:500] + non_existing_keys

    # Benchmark Target A: Open Addressing Hash Table Lookups
    start_time = time.time_ns()
    for key in search_keys:
        hash_table.search(key)
    end_time = time.time_ns()
    hash_duration = end_time - start_time

    # Benchmark Target B: Standard One-Dimensional Array Lookups
    start_time = time.time_ns()
    for key in search_keys:
        # Mimic exact O(N) linear scan approach
        found = None
        for item in array_list:
            if item.product_id == key:
                found = item
                break
    end_time = time.time_ns()
    array_duration = end_time - start_time

    print(f"Total Execution Time (Hash Table): {hash_duration} ns")
    print(f"Total Execution Time (1D Array Sequential Scan): {array_duration} ns")
    efficiency_factor = array_duration / hash_duration if hash_duration > 0 else 0
    print(f"Analysis Verdict: Hash table lookups proved ~{efficiency_factor:.2f}x faster in execution density.")


# Interactive CLI Orchestration System
def main():
    # Instantiate central repository context
    inventory = LinearProbingHashTable(capacity=15)

    # Seed sample baseline datasets
    inventory.insert(Medicine("MED001", "Paracetamol", "Tablets", 12.50, 200))
    inventory.insert(Medicine("MED002", "Cough Syrup Plus", "Syrup", 18.90, 85))
    inventory.insert(Medicine("MED003", "Vitamin C Complex", "Supplements", 45.00, 120))
    inventory.insert(Medicine("MED004", "Amoxicillin Capsule", "Tablets", 35.20, 60))
    inventory.insert(Medicine("MED005", "Ibuprofen Liquid", "Syrup", 15.00, 150))

    while True:
        print("\n==========================================")
        print("  PHARMACY LOCAL INVENTORY MANAGEMENT SYSTEM")
        print("==========================================")
        print("1. Display Inventory Records")
        print("2. Insert New Pharmacy Product")
        print("3. Search Product by ID Key")
        print("4. Execute Performance Benchmarking Analysis")
        print("5. Exit System")
        print("==========================================")

        choice = input("Select operation interface code (1-5): ").strip()

        if choice == "1":
            inventory.display_table()

        elif choice == "2":
            print("\n--- Insert Record Portal ---")
            pid = input("Enter Product ID (Unique): ").strip()
            name = input("Enter Medicine Name: ").strip()
            cat = input("Enter Category (Tablets/Syrup/Supplements): ").strip()
            try:
                price = float(input("Enter Unit Price (RM): "))
                stock = int(input("Enter Initial Stock Units: "))
                new_item = Medicine(pid, name, cat, price, stock)
                if inventory.insert(new_item):
                    print("Success: Record safely mapped into memory structure.")
            except ValueError:
                print("Error: Invalid numeric parameters provided.")

        elif choice == "3":
            print("\n--- Query Structural Registry ---")
            target_key = input("Enter target Product ID key: ").strip()
            record = inventory.search(target_key)
            if record:
                print(f"\nMatch Found!\n{record}")
            else:
                print("\nError Code 404: Key element not mapped within structural context.")

        elif choice == "4":
            run_performance_comparison()

        elif choice == "5":
            print("System components clean. Shutting down environment.")
            break
        else:
            print("Invalid system instruction entered. Retry options entry.")


if __name__ == "__main__":
    main()