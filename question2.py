import time


class Transaction:
    """
    Entity class representing an immutable client financial transaction record.
    """

    def __init__(self, transaction_id: int, customer_name: str, product_name: str, amount: float,
                 transaction_date: str):
        self.transaction_id = transaction_id
        self.customer_name = customer_name
        self.product_name = product_name
        self.amount = amount
        self.transaction_date = transaction_date

    def __str__(self):
        return f"ID: {self.transaction_id} | Client: {self.customer_name:<10} | Item: {self.product_name:<12} | Total: RM{self.amount:<7.2f} | Date: {self.transaction_date}"


class TransactionProcessor:
    """
    Algorithmic orchestrator housing pure divide-and-conquer processing paradigms.
    """

    def __init__(self):
        self.recursive_calls = 0

    def merge_sort(self, data_list: list) -> list:
        """
        Pure implementation of the classical Merge Sort strategy.
        Strictly partitions processing operations across isolated sub-arrays.
        """
        self.recursive_calls += 1

        # --- BASE CASE (Termination Threshold) ---
        if len(data_list) <= 1:
            return data_list

        # --- DIVIDE STEP ---
        # Locate mid-point segmentation balance
        mid = len(data_list) // 2

        # Split collection into separate independent fragments
        left_slice = data_list[:mid]
        right_slice = data_list[mid:]

        # --- CONQUER STEP ---
        # Recursively execute individual structural splits
        sorted_left = self.merge_sort(left_slice)
        sorted_right = self.merge_sort(right_slice)

        # --- COMBINE STEP ---
        # Assemble processed structures back into unified container
        return self._merge_blocks(sorted_left, sorted_left, sorted_right)

    def _merge_blocks(self, original_debug, left, right) -> list:
        """Combines two sorted lists into a single consolidated structure."""
        combined = []
        i = j = 0

        # Scan active fragments sequentially to ensure proper numerical placement
        while i < len(left) and j < len(right):
            if left[i].transaction_id <= right[j].transaction_id:
                combined.append(left[i])
                i += 1
            else:
                combined.append(right[j])
                j += 1

        # Drain any remaining tracking items from memory arrays
        while i < len(left):
            combined.append(left[i])
            i += 1
        while j < len(right):
            combined.append(right[j])
            j += 1

        return combined

    def binary_search_recursive(self, data_list: list, low: int, high: int, target_id: int) -> int:
        """
        Pure implementation of the Binary Search strategy.
        Halves search vectors iteratively to locate elements in O(log N) time.
        """
        # --- BASE CASE (Search Boundary Exhausted) ---
        if low > high:
            return -1

        # --- DIVIDE STEP ---
        mid = (low + high) // 2

        # --- CONQUER & COMBINE STEPS ---
        if data_list[mid].transaction_id == target_id:
            return mid  # Target element located successfully
        elif data_list[mid].transaction_id > target_id:
            # Safely trace the left structural partition
            return self.binary_search_recursive(data_list, low, mid - 1, target_id)
        else:
            # Safely trace the right structural partition
            return self.binary_search_recursive(data_list, mid + 1, high, target_id)

    @staticmethod
    def linear_search(data_list: list, target_id: int) -> int:
        """Standard sequential line scan serving as an experimental baseline."""
        for index, transaction in enumerate(data_list):
            if transaction.transaction_id == target_id:
                return index
        return -1


# Runtime Driver Application
def main():
    processor = TransactionProcessor()

    # Seed an unsorted list of 12 distinct customer transaction records
    dataset = [
        Transaction(1094, "Mishath", "MacBook Pro", 8499.00, "2026-06-20"),
        Transaction(1012, "Sarah", "iPhone 15", 4399.00, "2026-06-21"),
        Transaction(1055, "Alex", "Sony WH-1000", 1299.00, "2026-06-22"),
        Transaction(1003, "David", "Mechanical KB", 450.00, "2026-06-22"),
        Transaction(1087, "Emma", "4K Monitor", 1850.00, "2026-06-23"),
        Transaction(1021, "John", "Logitech Mouse", 399.00, "2026-06-24"),
        Transaction(1044, "Sophia", "iPad Air", 2999.00, "2026-06-24"),
        Transaction(1072, "Daniel", "USB-C Dock", 280.00, "2026-06-25"),
        Transaction(1033, "Olivia", "Desk Mat", 89.00, "2026-06-25"),
        Transaction(1061, "Michael", "Gaming Chair", 1150.00, "2026-06-26"),
        Transaction(1100, "Chloe", "External SSD", 650.00, "2026-06-26"),
        Transaction(1015, "Ethan", "Desk Lamp", 120.00, "2026-06-27")
    ]

    is_sorted = False

    while True:
        print("\n" + "=" * 50)
        print("     DIVIDE & CONQUER TRANSACTION PROCESSOR")
        print("=" * 50)
        print("1. Display Unfiltered Transaction Registry")
        print("2. Sort Dataset via Divide & Conquer (Merge Sort)")
        print("3. Query Transaction ID (High-Speed Binary Search)")
        print("4. Query Transaction ID (Sequential Linear Search)")
        print("5. Display Algorithmic Complexity Analytical Metrics")
        print("6. Terminate Operational Console")
        print("=" * 50)

        choice = input("Enter selected process command: ").strip()

        if choice == "1":
            print("\n--- CURRENT TRANSACTIONS LOG ---")
            for t in dataset:
                print(t)

        elif choice == "2":
            print("\n--- EXECUTION REPORT: CONCURRENT MERGE SORT ---")
            print("State Matrix Prior to Computational Sort Processing:")
            for t in dataset:
                print(f" -> ID: {t.transaction_id}")

            processor.recursive_calls = 0
            start_time = time.time_ns()
            dataset = processor.merge_sort(dataset)
            end_time = time.time_ns()

            is_sorted = True
            print("\nState Matrix Post Algorithmic Processing Complete:")
            for t in dataset:
                print(t)
            print(f"\nExecution Duration Metrics: {end_time - start_time} ns")
            print(f"Total Structural Splitting Invocations Tracked: {processor.recursive_calls}")

        elif choice == "3":
            if not is_sorted:
                print(
                    "\n[WARNING] Binary search operations require an ordered index registry. Run the Merge Sort routine first.")
                continue

            try:
                target = int(input("\nEnter operational numerical transaction key to query: "))
                start_time = time.time_ns()
                idx = processor.binary_search_recursive(dataset, 0, len(dataset) - 1, target)
                end_time = time.time_ns()

                if idx != -1:
                    print(f"\nElement located at index position [{idx}] in {end_time - start_time} ns:\n{dataset[idx]}")
                else:
                    print(
                        f"\nSearch criteria returned null. Element {target} not mapped within tracking tables. Took {end_time - start_time} ns.")
            except ValueError:
                print("Error: Search query key must be numeric.")

        elif choice == "4":
            try:
                target = int(input("\nEnter operational numerical transaction key to query: "))
                start_time = time.time_ns()
                idx = processor.linear_search(dataset, target)
                end_time = time.time_ns()

                if idx != -1:
                    print(f"\nElement located at index position [{idx}] in {end_time - start_time} ns:\n{dataset[idx]}")
                else:
                    print(
                        f"\nSearch criteria returned null. Element {target} not mapped within tracking tables. Took {end_time - start_time} ns.")
            except ValueError:
                print("Error: Search query key must be numeric.")

        elif choice == "5":
            print("\n" + "#" * 55)
            print("        ALGORITHMIC COMPLEXITY DATA MATRIX")
            print("#" * 55)
            print(f"{'Algorithm Pattern':<20} | {'Best Case':<12} | {'Average Case':<12} | {'Worst Case':<12}")
            print("-" * 55)
            print(f"{'Merge Sort':<20} | {'O(N log N)':<12} | {'O(N log N)':<12} | {'O(N log N)':<12}")
            print(f"{'Binary Search':<20} | {'O(1)':<12} | {'O(log N)':<12} | {'O(log N)':<12}")
            print(f"{'Linear Search':<20} | {'O(1)':<12} | {'O(N)':<12} | {'O(N)':<12}")
            print("#" * 55)

        elif choice == "6":
            print("De-allocating engine resources. Exit sequence complete.")
            break
        else:
            print("Invalid input sequence detected.")


if __name__ == "__main__":
    main()