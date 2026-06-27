import threading
import time


def compute_factorial(n: int) -> int:
    """
    Computes a sequence value down to its base configuration using iterative scaling.
    Keeps a tight loop structure to prevent call stack issues during computation.
    """
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


class BenchmarkThread(threading.Thread):
    """Encapsulates worker execution threads within separate processing spaces."""

    def __init__(self, target_num: int):
        super().__init__()
        self.target_num = target_num
        self.execution_start = 0
        self.execution_end = 0
        self.output_value = None

    def run(self):
        self.execution_start = time.time_ns()
        self.output_value = compute_factorial(self.target_num)
        self.execution_end = time.time_ns()


def execute_multithreaded_suite() -> int:
    """Executes target factorial operations concurrently across distinct active threads."""
    # Create distinct worker tasks
    thread_a = BenchmarkThread(50)
    thread_b = BenchmarkThread(100)
    thread_c = BenchmarkThread(200)

    # Capture absolute baseline start time across structures
    global_start_time = time.time_ns()

    # Spin up concurrent hardware processes
    thread_a.start()
    thread_b.start()
    thread_c.start()

    # Maintain block safety locks until operations resolve completely
    thread_a.join()
    thread_b.join()
    thread_c.join()

    # Identify absolute terminal latency threshold values
    global_end_time = max(thread_a.execution_end, thread_b.execution_end, thread_c.execution_end)

    # Calculate total processing latency overhead
    return global_end_time - global_start_time


def execute_single_threaded_suite() -> int:
    """Runs data calculations sequentially through a single primary processing loop."""
    start_time = time.time_ns()
    compute_factorial(50)
    compute_factorial(100)
    compute_factorial(200)
    end_time = time.time_ns()

    return end_time - start_time


if __name__ == "__main__":
    print("=" * 60)
    print("      CONCURRENT ENGINE PERFORMANCE TESTING SUITE")
    print("=" * 60)

    multithreaded_metrics = []
    single_threaded_metrics = []
    rounds_count = 10

    print("\n[Executing Part 1/2]: Running Multithreaded Processing Engine Rounds...")
    for round_idx in range(1, rounds_count + 1):
        latency_ns = execute_multithreaded_suite()
        multithreaded_metrics.append(latency_ns)
        print(f" -> Execution Interval Round {round_idx:02d}: {latency_ns:,} ns")

    print("\n[Executing Part 2/2]: Running Sequential Single-Threaded Engine Rounds...")
    for round_idx in range(1, rounds_count + 1):
        latency_ns = execute_single_threaded_suite()
        single_threaded_metrics.append(latency_ns)
        print(f" -> Execution Interval Round {round_idx:02d}: {latency_ns:,} ns")

    # Aggregate metric analysis conversion values
    avg_multithread = sum(multithreaded_metrics) / rounds_count
    avg_single_thread = sum(single_threaded_metrics) / rounds_count

    print("\n" + "#" * 60)
    print("         CONSOLIDATED ENGINE BENCHMARK METRICS SUMMARY")
    print("#" * 60)
    print(f"Average Concurrent Multithreaded Processing Latency: {avg_multithread:,.2f} ns")
    print(f"Average Sequential Single-Threaded Processing Latency: {avg_single_thread:,.2f} ns")
    print(f"Performance Delta Variance Index: {avg_multithread / avg_single_thread:.2f}x execution profile")
    print("#" * 60)