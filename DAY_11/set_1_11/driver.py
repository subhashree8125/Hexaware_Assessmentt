from main import process_applicants


# Task 4 - Create a list of ten applicants

applicants: list[dict] = [

    {
        "name": "Arun",
        "age": 25,
        "income": 50000,
        "score": 780,
        "employment": "Salaried",
        "loans": 1,
        "existing_emi": 5000,
        "new_emi": 10000
    },

    {
        "name": "Priya",
        "age": 19,
        "income": 40000,
        "score": 720,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 5000
    },

    {
        "name": "Kumar",
        "age": 35,
        "income": 45000,
        "score": 620,
        "employment": "Salaried",
        "loans": 1,
        "existing_emi": 5000,
        "new_emi": 5000
    },

    {
        "name": "Meena",
        "age": 30,
        "income": 0,
        "score": 750,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 5000
    },

    {
        "name": "Ravi",
        "age": 40,
        "income": 60000,
        "score": 720,
        "employment": "Salaried",
        "loans": 2,
        "existing_emi": 10000,
        "new_emi": 10000
    },

    {
        "name": "Divya",
        "age": 30,
        "income": 30000,
        "score": 800,
        "employment": "Salaried",
        "loans": 1,
        "existing_emi": 10000,
        "new_emi": 10000
    },

    {
        "name": "Suresh",
        "age": 45,
        "income": 70000,
        "score": 760,
        "employment": "Self-Employed",
        "loans": 1,
        "existing_emi": 10000,
        "new_emi": 15000
    },

    {
        "name": "Kavya",
        "age": 32,
        "income": 50000,
        "score": 680,
        "employment": "Salaried",
        "loans": 3,
        "existing_emi": 5000,
        "new_emi": 5000
    },

    {
        "name": "Manoj",
        "age": 65,
        "income": 80000,
        "score": 790,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 10000
    },

    {
        "name": "Anitha",
        "age": 29,
        "income": 45000,
        "score": 950,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 5000
    }

]


# Task 5 - Display loan decision table

def main() -> None:

    results: list[dict] = process_applicants(applicants)

    print(f"\n{'=' * 85}")
    print(f"{'LOAN ELIGIBILITY DECISION TABLE':^85}")
    print(f"{'=' * 85}")

    print(
        f"{'Applicant':<12}"
        f"{'Decision':<15}"
        f"{'EMI Ratio':<15}"
        f"{'Loan Product':<20}"
        f"{'Interest Rate':<15}"
    )

    print(f"{'-' * 85}")

    # Display each applicant result

    for result in results:

        print(
            f"{result['name']:<12}"
            f"{result['decision']:<15}"
            f"{result['ratio']:<15.2f}"
            f"{result['product']:<20}"
            f"{result['interest']:<15.2f}"
        )

    print(f"{'=' * 85}")


# Start program execution

if __name__ == "__main__":
    main()
