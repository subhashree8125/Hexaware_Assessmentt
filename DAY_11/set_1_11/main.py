# Task 3 - Check credit score and select loan product using match case

def check_credit_score(score: int) -> tuple[str, float]:

    match score:
        case score if 750 <= score <= 900:
            return "Premium Loan", 9.0

        case score if 700 <= score <= 749:
            return "Standard Loan", 11.0

        case score if 650 <= score <= 699:
            return "Basic Loan", 13.0

        case _:
            return "Not Available", 0.0


# Task 2 - Check loan eligibility

def check_eligibility(applicant: dict) -> dict:

    # Get applicant details

    name: str = applicant["name"]
    age: int = applicant["age"]
    income: float = applicant["income"]
    score: int = applicant["score"]
    employment: str = applicant["employment"]
    loans: int = applicant["loans"]
    existing_emi: float = applicant["existing_emi"]
    new_emi: float = applicant["new_emi"]

    decision: str = "Rejected"
    reason: str = ""
    ratio: float = 0.0
    product: str = "Not Available"
    interest: float = 0.0

    # Rule 1 - Check age and input validity

    if age < 0:
        reason = "Invalid age"

    elif income <= 0:
        reason = "Invalid income"

    elif score < 300 or score > 900:
        reason = "Invalid credit score"

    elif loans < 0 or existing_emi < 0 or new_emi < 0:
        reason = "Invalid loan details"

    # Rule 2 - Check age eligibility

    elif age < 21 or age > 60:
        reason = "Age not eligible"

    else:

        # Rule 3 - Check income to EMI ratio

        total_emi: float = existing_emi + new_emi
        ratio = (total_emi / income) * 100

        if ratio > 50:
            reason = "EMI ratio too high"

        # Rule 4 - Check credit score eligibility

        elif score < 650:
            reason = "Low credit score"

        else:

            # Rule 5 - Check employment type

            if employment == "Salaried":
                employment_ok: bool = True

            elif employment == "Self-Employed":
                employment_ok = income >= 40000

            else:
                employment_ok = False

            if not employment_ok:
                reason = "Employment not eligible"

            # Rule 6 - Check existing loan limit

            elif loans > 2:
                reason = "Existing loan limit exceeded"

            else:

                # Get loan product and interest rate

                product, interest = check_credit_score(score)

                decision = "Approved"
                reason = "All conditions satisfied"

    return {
        "name": name,
        "decision": decision,
        "reason": reason,
        "ratio": ratio,
        "product": product,
        "interest": interest
    }


# Task 4 - Process ten applicants using loops

def process_applicants(applicants: list[dict]) -> list[dict]:

    results: list[dict] = []
    approval_count: int = 0
    approval_limit: int = 3

    print(f"\nLoan Application Processing Started")

    for applicant in applicants:

        # Skip invalid records using continue

        if (
            applicant["age"] < 0
            or applicant["income"] <= 0
            or applicant["score"] < 300
            or applicant["score"] > 900
        ):
            print(f"Skipping invalid applicant: {applicant['name']}")
            continue

        result: dict = check_eligibility(applicant)
        results.append(result)

        print(f"Processing applicant: {applicant['name']}")

        # Count approved applicants

        if result["decision"] == "Approved":
            approval_count += 1

            # Stop when daily approval limit is reached

            if approval_count >= approval_limit:
                print(f"Daily approval limit reached")
                break

    else:
        # Executes when loop finishes without break

        print(f"All applicants processed successfully")

    print(f"Total approved applications: {approval_count}")

    return results
