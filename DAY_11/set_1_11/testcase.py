from main import check_eligibility


# Test applicant details

test_applicants = [

    {
        "name": "Test1",
        "age": 25,
        "income": 50000,
        "score": 780,
        "employment": "Salaried",
        "loans": 1,
        "existing_emi": 5000,
        "new_emi": 10000
    },

    {
        "name": "Test2",
        "age": -5,
        "income": 40000,
        "score": 720,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 5000
    },

    {
        "name": "Test3",
        "age": 25,
        "income": 0,
        "score": 750,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 5000
    },

    {
        "name": "Test4",
        "age": 25,
        "income": 50000,
        "score": 950,
        "employment": "Salaried",
        "loans": 0,
        "existing_emi": 0,
        "new_emi": 5000
    },

    {
        "name": "Test5",
        "age": 30,
        "income": 30000,
        "score": 800,
        "employment": "Salaried",
        "loans": 1,
        "existing_emi": 10000,
        "new_emi": 10000
    },

    {
        "name": "Test6",
        "age": 35,
        "income": 60000,
        "score": 720,
        "employment": "Salaried",
        "loans": 3,
        "existing_emi": 5000,
        "new_emi": 5000
    }
]


# Expected decisions for each test

expected_results = [
    "Approved",
    "Rejected",
    "Rejected",
    "Rejected",
    "Rejected",
    "Rejected"
]


# Execute test cases

def run_tests():

    passed: int = 0

    print(f"\nLoan Eligibility Test Results")

    for i in range(len(test_applicants)):

        result = check_eligibility(test_applicants[i])

        actual = result["decision"]
        expected = expected_results[i]

        if actual == expected:
            print(f"Test {i + 1}: PASS")
            passed += 1

        else:
            print(f"Test {i + 1}: FAIL")

    print(f"\nTotal Tests: {len(test_applicants)}")
    print(f"Passed: {passed}")
    print(f"Failed: {len(test_applicants) - passed}")


if __name__ == "__main__":
    run_tests()
