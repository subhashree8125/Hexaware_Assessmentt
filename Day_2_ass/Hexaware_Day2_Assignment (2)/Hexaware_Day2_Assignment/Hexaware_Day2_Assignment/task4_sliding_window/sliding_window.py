"""
Task 4: Find the busiest continuous three-hour period.

"""
import random
def create_sample_traffic():
    random_generator = random.Random(42)   
    hourly_baseline = [
        35, 30, 25, 20, 18, 22, 40, 65, 85, 95, 100, 105,
        110, 108, 102, 100, 115, 130, 145, 150, 125, 90, 65, 45
    ]

    traffic = []
    for hour, baseline in enumerate(hourly_baseline):
        for minute in range(60):
            small_change = random_generator.randint(-12, 12)
            traffic.append(max(0, baseline + small_change))

    return traffic
def busiest_window(requests_per_minute, window_size=180):
    if window_size <= 0 or window_size > len(requests_per_minute):
        raise ValueError("Window size must be between 1 and the data length.")  
    current_total = sum(requests_per_minute[:window_size])
    maximum_total = current_total
    best_start = 0

    
    for right in range(window_size, len(requests_per_minute)):
        current_total -= requests_per_minute[right - window_size]
        current_total += requests_per_minute[right]

        if current_total > maximum_total:
            maximum_total = current_total
            best_start = right - window_size + 1

    return best_start, best_start + window_size - 1, maximum_total

def minute_to_time(minute_number):
    hour = minute_number // 60
    minute = minute_number % 60
    return f"{hour:02d}:{minute:02d}"

def main():
    traffic = create_sample_traffic()
    start_minute, end_minute, total_requests = busiest_window(traffic)

    print("TASK 4 - SLIDING WINDOW")
    print("Number of minute readings:", len(traffic))
    print("Window length: 180 minutes (3 hours)")
    print("Busiest window starts at:", minute_to_time(start_minute))
    print("Busiest window ends at:", minute_to_time(end_minute + 1))
    print("Total requests in the window:", total_requests)
    print(f"Average requests per minute: {total_requests / 180:.2f}")
    print("\nNote: this result uses generated sample data, not live traffic.")


if __name__ == "__main__":
    main()
