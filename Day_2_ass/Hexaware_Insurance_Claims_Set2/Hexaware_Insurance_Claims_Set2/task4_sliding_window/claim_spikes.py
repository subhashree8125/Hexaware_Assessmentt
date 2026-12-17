def longest_busy_streak(daily_claims, limit=100):
    longest = 0
    current = 0
    best_start = -1
    current_start = 0

    for day, count in enumerate(daily_claims):
        if count > limit:
            if current == 0:
                current_start = day
            current += 1
            if current > longest:
                longest = current
                best_start = current_start
        else:
            current = 0

    if longest == 0:
        return 0, -1, -1
    return longest, best_start, best_start + longest - 1


def main():
    daily_claims = [75, 110, 125, 140, 90, 105, 115, 130, 80, 95, 120, 135]
    days, start, end = longest_busy_streak(daily_claims)

    print("CLAIM SPIKE ANALYSIS")
    print("Daily claim counts:", daily_claims)
    print("Longest consecutive busy days:", days)
    if days:
        print("Busy streak day positions:", start + 1, "to", end + 1)
    else:
        print("No day exceeded 100 claims.")
    print("Empty input:", longest_busy_streak([]))
    print("No spike:", longest_busy_streak([20, 50, 100, 75]))


if __name__ == "__main__":
    main()
