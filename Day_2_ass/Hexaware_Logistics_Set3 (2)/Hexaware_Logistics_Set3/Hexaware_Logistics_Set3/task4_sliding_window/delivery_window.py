def busiest_four_hour_window(parcel_counts):
    if len(parcel_counts) < 4:
        return [], 0

    current_total = sum(parcel_counts[:4])
    highest_total = current_total
    best_start = 0

    for i in range(4, len(parcel_counts)):
        current_total = current_total - parcel_counts[i - 4] + parcel_counts[i]

        if current_total > highest_total:
            highest_total = current_total
            best_start = i - 3

    best_window = parcel_counts[best_start:best_start + 4]
    average = highest_total / 4

    return best_window, average


def main():
    hourly_parcels = [35, 40, 55, 70, 90, 110, 125, 105, 95, 80, 60, 45]

    window, average = busiest_four_hour_window(hourly_parcels)

    print("DELIVERY WINDOW ANALYSIS")
    print("Hourly parcel counts:", hourly_parcels)
    print("Busiest 4-hour window:", window)
    print("Highest average parcels per hour:", average)
    print("Empty input:", busiest_four_hour_window([]))


if __name__ == "__main__":
    main()
