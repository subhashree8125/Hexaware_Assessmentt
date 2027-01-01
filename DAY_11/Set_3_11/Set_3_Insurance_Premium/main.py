# Set 3 - Insurance Premium Bands

def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)

    if bmi < 18.5:
        if bmi > 0:
            category = "Underweight"
            loading = 0.05
        else:
            category = "Invalid"
            loading = 0
    elif bmi < 25:
        category = "Normal"
        loading = 0
    elif bmi < 30:
        category = "Overweight"
        loading = 0.10
    else:
        category = "Obese"
        loading = 0.20

    return bmi, category, loading


def calculate_base_premium(age, term):
    match (age, term):
        case (a, t) if 18 <= a <= 30 and t == 5:
            return 4000
        case (a, t) if 18 <= a <= 30 and t == 10:
            return 6000
        case (a, t) if 18 <= a <= 30 and t == 15:
            return 8000
        case (a, t) if 31 <= a <= 45 and t == 5:
            return 5000
        case (a, t) if 31 <= a <= 45 and t == 10:
            return 7500
        case (a, t) if 31 <= a <= 45 and t == 15:
            return 10000
        case (a, t) if 46 <= a <= 60 and t == 5:
            return 7000
        case (a, t) if 46 <= a <= 60 and t == 10:
            return 10500
        case (a, t) if 46 <= a <= 60 and t == 15:
            return 14000
        case (a, t) if 61 <= a <= 65 and t == 5:
            return 9000
        case (a, t) if 61 <= a <= 65 and t == 10:
            return 13500
        case (a, t) if 61 <= a <= 65 and t == 15:
            return 18000
        case _:
            return None


def calculate_premium(applicant):
    age = applicant["age"]
    weight = applicant["weight"]
    height = applicant["height"]
    smoker = applicant["smoker"]
    term = applicant["term"]

    if not (18 <= age <= 65 and term in (5, 10, 15)):
        print(applicant["name"], "- Ineligible")
        return

    if weight <= 0 or height <= 0:
        print(applicant["name"], "- Invalid height or weight")
        return

    bmi, category, bmi_loading = calculate_bmi(weight, height)

    if category == "Invalid":
        print(applicant["name"], "- Invalid BMI")
        return

    if smoker.lower() == "yes":
        smoker_loading = 0.25
    else:
        smoker_loading = 0

    base = calculate_base_premium(age, term)

    # Multiplication is performed after the values inside parentheses are added.
    final_premium = base * (1 + bmi_loading + smoker_loading)

    print("--------------------------------")
    print("Applicant:", applicant["name"])
    print("Age:", age)
    print("BMI:", round(bmi, 2))
    print("BMI Category:", category)
    print("Smoker:", smoker)
    print("Policy Term:", term, "years")
    print("Base Premium: Rs.", base)
    print("BMI Loading:", bmi_loading * 100, "%")
    print("Smoker Loading:", smoker_loading * 100, "%")
    print("Final Premium: Rs.", round(final_premium, 2))


applicants = [
    {"name": "Arun", "age": 25, "weight": 60, "height": 1.70, "smoker": "no", "term": 5},
    {"name": "Priya", "age": 35, "weight": 70, "height": 1.65, "smoker": "yes", "term": 10},
    {"name": "Kumar", "age": 48, "weight": 85, "height": 1.75, "smoker": "no", "term": 15},
    {"name": "Divya", "age": 29, "weight": 45, "height": 1.65, "smoker": "no", "term": 10},
    {"name": "Ravi", "age": 55, "weight": 95, "height": 1.70, "smoker": "yes", "term": 5},
    {"name": "Meena", "age": 42, "weight": 65, "height": 1.60, "smoker": "no", "term": 15},
    {"name": "Suresh", "age": 63, "weight": 75, "height": 1.70, "smoker": "yes", "term": 10},
    {"name": "Vijay", "age": 17, "weight": 60, "height": 1.70, "smoker": "no", "term": 5}
]


def main():
    print("INSURANCE PREMIUM DETAILS")

    for applicant in applicants:
        calculate_premium(applicant)

    # Batch validation: break stops the loop when an invalid applicant is found.
    print("\nBATCH VALIDATION")

    for applicant in applicants:
        if not (18 <= applicant["age"] <= 65
                and applicant["term"] in (5, 10, 15)):
            print("Invalid applicant found:", applicant["name"])
            print("Batch validation stopped.")
            break
    else:
        print("All applicants are valid.")

    # Check a batch containing only the first seven valid applicants.
    print("\nVALID BATCH CHECK")

    valid_applicants = applicants[:7]

    for applicant in valid_applicants:
        if not (18 <= applicant["age"] <= 65
                and applicant["term"] in (5, 10, 15)):
            print("Invalid applicant found:", applicant["name"])
            break
    else:
        print("All applicants are valid.")

    # Demonstrate type conversion errors.
    print("\nTYPE CONVERSION ERRORS")

    try:
        age = int("twenty five")
    except ValueError:
        print("String to integer conversion failed: ValueError.")

    try:
        age = int("")
    except ValueError:
        print("Empty input conversion failed: ValueError.")

    age = int("25")
    print("Successful conversion:", age)


if __name__ == "__main__":
    main()
