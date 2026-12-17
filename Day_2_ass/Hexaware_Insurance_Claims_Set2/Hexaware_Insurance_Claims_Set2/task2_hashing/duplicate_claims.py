class ClaimHashTable:
    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def clean_text(self, value):
        return "".join(value.lower().split())

    def insert(self, policy_number, incident_date, claim_id):
        key = (self.clean_text(policy_number), self.clean_text(incident_date))
        index = hash(key) % self.size
        bucket = self.buckets[index]

        for old_key, claim_ids in bucket:
            if old_key == key:
                claim_ids.append(claim_id)
                return

        bucket.append((key, [claim_id]))

    def find_duplicates(self):
        duplicates = []
        for bucket in self.buckets:
            for key, claim_ids in bucket:
                if len(claim_ids) > 1:
                    duplicates.append((key, claim_ids))
        return duplicates


def main():
    claims = [
        ("POLICY 123", "2026-12-01", "CL001"),
        ("policy123", "2026-12-01", "CL002"),
        ("POLICY 456", "2026-12-02", "CL003"),
        ("POLICY  123", "2026-12-01", "CL004"),
        ("POLICY 789", "2026-12-03", "CL005")
    ]

    table = ClaimHashTable()
    for policy, date, claim_id in claims:
        table.insert(policy, date, claim_id)

    print("DUPLICATE CLAIM CHECK")
    print("Duplicate or near-duplicate claims:", table.find_duplicates())
    print("Empty input:", ClaimHashTable().find_duplicates())


if __name__ == "__main__":
    main()
