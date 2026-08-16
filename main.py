import time
import concurrent.futures
import os

# Simulate a single unit of work that takes some time
def process_request(request_id, duration_seconds=0.1):
    """
    Simulates processing a single request.
    In a real system, this could be a database query, complex calculation, etc.
    """
    # print(f"Processing request {request_id}...") # Optional: uncomment for more verbose output
    time.sleep(duration_seconds)
    # print(f"Finished request {request_id}.") # Optional: uncomment for more verbose output
    return f"Request {request_id} processed in {duration_seconds}s"

def simulate_sequential_processing(num_requests, request_duration):
    """
    Demonstrates a non-scalable approach: processing requests one by one.
    This simulates a single-threaded server or a system with limited resources
    that cannot handle concurrent tasks effectively.
    """
    print(f"\n--- Simulating SEQUENTIAL Processing ({num_requests} requests) ---")
    start_time = time.perf_counter()
    results = []
    for i in range(num_requests):
        results.append(process_request(i + 1, request_duration))
    end_time = time.perf_counter()
    total_time = end_time - start_time
    print(f"Sequential processing completed in {total_time:.4f} seconds.")
    # This clearly shows that total time scales linearly with the number of requests,
    # making it slow under high load. This is an example of a system NOT scaling well.
    return total_time

def simulate_concurrent_processing(num_requests, request_duration, max_workers):
    """
    Demonstrates a more scalable approach: processing requests concurrently using a thread pool.
    This simulates a system that can utilize multiple resources (e.g., CPU cores, worker threads)
    to handle multiple tasks simultaneously, improving responsiveness under load.
    """
    print(f"\n--- Simulating CONCURRENT Processing ({num_requests} requests, {max_workers} workers) ---")
    start_time = time.perf_counter()
    results = []
    # Using ThreadPoolExecutor to simulate multiple "workers" handling requests in parallel.
    # This is analogous to adding more servers (horizontal scaling) or more CPU cores (vertical scaling)
    # to handle increased demand.
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all requests to the executor
        future_to_request = {executor.submit(process_request, i + 1, request_duration): i + 1 for i in range(num_requests)}
        for future in concurrent.futures.as_completed(future_to_request):
            request_id = future_to_request[future]
            try:
                data = future.result()
                results.append(data)
            except Exception as exc:
                print(f'Request {request_id} generated an exception: {exc}')
    end_time = time.perf_counter()
    total_time = end_time - start_time
    print(f"Concurrent processing completed in {total_time:.4f} seconds.")
    # The total time is significantly less than sequential, demonstrating how
    # leveraging concurrency (a form of resource utilization) improves scalability
    # by handling more work in parallel.
    return total_time

if __name__ == "__main__":
    # Define simulation parameters
    NUM_REQUESTS = 10  # Number of requests to simulate
    REQUEST_DURATION = 0.1 # Duration of each request in seconds
    # Max workers for concurrent processing.
    # A higher number simulates more resources available to handle load.
    # We cap it at NUM_REQUESTS to ensure all requests can theoretically run in parallel if resources allow.
    MAX_CONCURRENT_WORKERS = min(NUM_REQUESTS, os.cpu_count() or 4) # Use CPU count or a default

    print("This example demonstrates the concept of 'Scalability'.")
    print("Scalability is a system's ability to handle increasing workload by adding resources.")
    print(f"Simulating {NUM_REQUESTS} requests, each taking {REQUEST_DURATION} seconds.")

    # Run the sequential (non-scalable) simulation
    sequential_time = simulate_sequential_processing(NUM_REQUESTS, REQUEST_DURATION)

    # Run the concurrent (scalable) simulation
    concurrent_time = simulate_concurrent_processing(NUM_REQUESTS, REQUEST_DURATION, MAX_CONCURRENT_WORKERS)

    print("\n--- Summary ---")
    print(f"Sequential Total Time: {sequential_time:.4f} seconds")
    print(f"Concurrent Total Time: {concurrent_time:.4f} seconds (using {MAX_CONCURRENT_WORKERS} workers)")

    if concurrent_time < sequential_time:
        print(f"\nConclusion: Concurrent processing was {sequential_time / concurrent_time:.2f} times faster.")
        print("This illustrates how a scalable system (by utilizing more resources concurrently)")
        print("can handle increased demand much more efficiently than a non-scalable one.")
        print("This is analogous to adding more servers or processing units to handle a Black Friday traffic surge.")
    else:
        print("\nConclusion: Concurrent processing was not significantly faster or even slower.")
        print("This might happen if the overhead of concurrency outweighs the benefits for very short tasks")
        print("or if MAX_CONCURRENT_WORKERS is too low relative to NUM_REQUESTS and CPU cores.")
        print("However, for real-world, longer tasks, concurrency typically demonstrates significant scalability benefits.")
