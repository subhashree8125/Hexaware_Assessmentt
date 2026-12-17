def is_route_palindrome(route):
    cleaned_route = ""

    for code in route:
        if code.isalnum():
            cleaned_route += code.lower()

    left = 0
    right = len(cleaned_route) - 1

    while left < right:
        if cleaned_route[left] != cleaned_route[right]:
            return False
        left += 1
        right -= 1

    return True


def main():
    route1 = "CHN-BLR-CHN"
    route2 = "CHN/BLR/MUM"

    print("DELIVERY ROUTE PALINDROME CHECK")
    print(route1, ":", is_route_palindrome(route1))
    print(route2, ":", is_route_palindrome(route2))
    print("Empty route:", is_route_palindrome(""))


if __name__ == "__main__":
    main()
