from typing import Dict, List, Union

SLAB_1_RATE: float = 2.50
SLAB_2_RATE: float = 4.00
SLAB_3_RATE: float = 6.00
SLAB_4_RATE: float = 8.00

FIXED_CHARGES: Dict[str, float] = {
    "domestic": 50.00,
    "commercial": 150.00,
    "industrial": 300.00
}

LATE_SURCHARGE_RATE: float = 0.05
ONLINE_REBATE_RATE: float = 0.02


def calculate_energy_charge(units: int) -> float:

    if units < 0:
        raise ValueError("Consumption cannot be negative.")
    elif units <= 100:
        energy_charge: float = units * SLAB_1_RATE
    elif units <= 200:
        energy_charge = (100 * SLAB_1_RATE) + ((units - 100) * SLAB_2_RATE)
    elif units <= 400:
        energy_charge = (100 * SLAB_1_RATE) + (100 * SLAB_2_RATE) + ((units - 200) * SLAB_3_RATE)
    else:
        energy_charge = (100 * SLAB_1_RATE) + (100 * SLAB_2_RATE) + (200 * SLAB_3_RATE) + ((units - 400) * SLAB_4_RATE)

    return energy_charge


def get_fixed_charge(category: str) -> float:

    match category.lower():
        case "domestic":
            fixed_charge: float = FIXED_CHARGES["domestic"]
        case "commercial":
            fixed_charge = FIXED_CHARGES["commercial"]
        case "industrial":
            fixed_charge = FIXED_CHARGES["industrial"]
        case _:
            raise ValueError("Category must be domestic, commercial, or industrial.")

    return fixed_charge


def calculate_bill(units: int, category: str, late_payment: bool, online_payment: bool) -> Dict[str, float]:

    energy_charge: float = calculate_energy_charge(units)
    fixed_charge: float = get_fixed_charge(category)
    subtotal: float = energy_charge + fixed_charge

    
    surcharge: float = subtotal * LATE_SURCHARGE_RATE if late_payment else 0.0
    rebate: float = subtotal * ONLINE_REBATE_RATE if online_payment else 0.0

    total: float = subtotal + surcharge - rebate

    return {
        "units": float(units),
        "energy_charge": energy_charge,
        "fixed_charge": fixed_charge,
        "subtotal": subtotal,
        "surcharge": surcharge,
        "rebate": rebate,
        "total": total
    }


def print_bill(units: int, category: str, late_payment: bool, online_payment: bool) -> None:
    bill: Dict[str, float] = calculate_bill(units, category, late_payment, online_payment)

    print("\n" + "=" * 48)
    print(f"{'ELECTRICITY BILL':^48}")
    print("=" * 48)
    print(f"{'Consumer category':<28}: {category.title():>17}")
    print(f"{'Consumption (units)':<28}: {units:>17}")
    print("-" * 48)
    print(f"{'Energy charge':<28}: ₹{bill['energy_charge']:>15.2f}")
    print(f"{'Fixed charge':<28}: ₹{bill['fixed_charge']:>15.2f}")
    print(f"{'Subtotal':<28}: ₹{bill['subtotal']:>15.2f}")
    print(f"{'Late-payment surcharge':<28}: ₹{bill['surcharge']:>15.2f}")
    print(f"{'Online-payment rebate':<28}: ₹{bill['rebate']:>15.2f}")
    print("-" * 48)
    print(f"{'AMOUNT PAYABLE':<28}: ₹{bill['total']:>15.2f}")
    print("=" * 48)


def print_monthly_statement(monthly_units: List[int]) -> None:
    print("\n12-MONTH CONSUMPTION STATEMENT")
    print("-" * 36)
    print(f"{'Month':<15}{'Units':>10}{'Energy charge':>15}")
    print("-" * 36)

    for index, units in enumerate(monthly_units):
        month: str = f"Month {index + 1}"
        charge: float = calculate_energy_charge(units)
        print(f"{month:<15}{units:>10}{charge:>15.2f}")

    print("-" * 36)


def accept_readings() -> List[int]:
    readings: List[int] = []
    print("\nEnter monthly readings. Type 'q' to finish.")

    while True:
        user_input: str = input("Enter consumption in units (or q): ").strip().lower()

        if user_input == "q":
            break

        try:
            units: int = int(user_input)
            if units < 0:
                print(f"Invalid reading: {units}. Reading cannot be negative.")
                continue
            readings.append(units)
            print(f"Reading {units} units added.")
        except ValueError:
            print(f"Invalid input '{user_input}'. Enter a whole number or q.")

    return readings


def main() -> None:
    print("UTILITY BILLING CALCULATOR")

    try:
        units: int = int(input("Enter current consumption in units: "))
        if units < 0:
            print("Invalid reading. Consumption cannot be negative.")
            return

        category: str = input("Enter category (domestic/commercial/industrial): ").strip().lower()
        late_input: str = input("Is the payment late? (yes/no): ").strip().lower()
        online_input: str = input("Is this an online payment? (yes/no): ").strip().lower()

        if late_input not in ("yes", "no") or online_input not in ("yes", "no"):
            print("Invalid payment option. Enter yes or no.")
            return

        print_bill(units, category, late_input == "yes", online_input == "yes")

        monthly_readings: List[int] = accept_readings()
        if len(monthly_readings) == 12:
            print_monthly_statement(monthly_readings)
        elif monthly_readings:
            print(f"\nYou entered {len(monthly_readings)} readings. A full statement needs 12 readings.")
            print_monthly_statement(monthly_readings)
        else:
            print("No monthly readings were entered.")

    except ValueError as error:
        print(f"Invalid input: {error}. Please enter valid details.")


if __name__ == "__main__":
    main()
