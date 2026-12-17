"""
Task 2: SKU lookup using separate chaining and Python's dictionary.

The custom hash table stores a list (chain) at each bucket. If two keys
map to the same bucket, both key-value pairs are stored in that list.
"""

from time import perf_counter


class ChainedHashTable:
    def __init__(self, capacity=1009):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]

    def _get_index(self, key):
        return hash(key) % self.capacity

    def insert(self, key, value):
        index = self._get_index(key)
        bucket = self.buckets[index]

        
        for position, (stored_key, _) in enumerate(bucket):
            if stored_key == key:
                bucket[position] = (key, value)
                return

        bucket.append((key, value))

    def get(self, key):
        index = self._get_index(key)

        for stored_key, stored_value in self.buckets[index]:
            if stored_key == key:
                return stored_value

        return None


def show_collision_example():
    print("Collision demonstration:")
    table = ChainedHashTable(capacity=5)

    
    keys_by_bucket = {}
    first_pair = None

    for number in range(100):
        key = f"SKU-{number}"
        bucket_number = table._get_index(key)
        if bucket_number in keys_by_bucket:
            first_pair = (keys_by_bucket[bucket_number], key, bucket_number)
            break
        keys_by_bucket[bucket_number] = key

    first_key, second_key, bucket_number = first_pair
    table.insert(first_key, "Product A")
    table.insert(second_key, "Product B")

    print(f"'{first_key}' and '{second_key}' both map to bucket {bucket_number}.")
    print("The bucket chain contains:", table.buckets[bucket_number])
    print("Both values can still be retrieved:")
    print(first_key, "->", table.get(first_key))
    print(second_key, "->", table.get(second_key))


def compare_lookup_time(number_of_skus=100_000):
    custom_table = ChainedHashTable(capacity=200_003)
    built_in_map = {}

    
    for number in range(number_of_skus):
        sku = f"SKU-{number:06d}"
        product_name = f"Product-{number}"
        custom_table.insert(sku, product_name)
        built_in_map[sku] = product_name

    
    search_keys = [f"SKU-{number:06d}" for number in range(number_of_skus)]

    start = perf_counter()
    for sku in search_keys:
        custom_table.get(sku)
    custom_time = perf_counter() - start

    start = perf_counter()
    for sku in search_keys:
        built_in_map.get(sku)
    dictionary_time = perf_counter() - start

    print("\nLookup benchmark")
    print("Number of SKUs:", number_of_skus)
    print(f"Custom chained hash table: {custom_time:.6f} seconds")
    print(f"Python dictionary:         {dictionary_time:.6f} seconds")

    if dictionary_time > 0:
        print(f"Dictionary/custom time ratio: {custom_time / dictionary_time:.2f}x")
    print("Note: timings vary by computer and Python run.")


def main():
    print("TASK 2 - HASHING AND HASHMAPS\n")
    show_collision_example()
    compare_lookup_time()


if __name__ == "__main__":
    main()
