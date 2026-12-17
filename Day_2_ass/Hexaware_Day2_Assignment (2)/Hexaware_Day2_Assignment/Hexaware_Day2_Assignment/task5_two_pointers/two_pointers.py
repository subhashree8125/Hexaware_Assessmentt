"""
Task 5: Find pairs of sorted order values that add up to a gift-card value.

"""


def find_gift_card_pairs(order_values, gift_card_value):
    if order_values != sorted(order_values):
        raise ValueError("The order values must be sorted in ascending order.")

    left = 0
    right = len(order_values) - 1
    matching_pairs = []

    while left < right:
        current_sum = order_values[left] + order_values[right]

        if current_sum == gift_card_value:
            matching_pairs.append(
                (order_values[left], order_values[right])
            )

            left_value = order_values[left]
            right_value = order_values[right]

            while left < right and order_values[left] == left_value:
                left += 1
            while left < right and order_values[right] == right_value:
                right -= 1

        elif current_sum < gift_card_value:
            left += 1
        else:
            right -= 1

    return matching_pairs


def main():
    order_values = [
        10, 20, 20, 30, 40, 50, 60, 70, 80, 90, 100
    ]
    gift_card_value = 100

    pairs = find_gift_card_pairs(order_values, gift_card_value)

    print("TASK 5 - TWO POINTERS")
    print("Sorted order values:", order_values)
    print("Gift-card value:", gift_card_value)
    print("\nMatching unique value pairs:")

    if pairs:
        for first, second in pairs:
            print(f"{first} + {second} = {gift_card_value}")
    else:
        print("No matching pairs found.")


if __name__ == "__main__":
    main()
