def merge_claim_lists(first, second):
    i, j = 0, 0
    merged = []

    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1

    while i < len(first):
        merged.append(first[i])
        i += 1

    while j < len(second):
        merged.append(second[j])
        j += 1

    return merged


def main():
    chennai_claims = [101, 104, 108, 115, 120]
    coimbatore_claims = [102, 105, 109, 112, 125]

    print("MERGE REGIONAL CLAIM LISTS")
    print("Chennai:", chennai_claims)
    print("Coimbatore:", coimbatore_claims)
    print("Merged list:", merge_claim_lists(chennai_claims, coimbatore_claims))
    print("First list empty:", merge_claim_lists([], [101, 103]))
    print("Second list empty:", merge_claim_lists([102, 104], []))
    print("Both lists empty:", merge_claim_lists([], []))


if __name__ == "__main__":
    main()
