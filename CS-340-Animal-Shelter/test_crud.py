from animal_shelter import AnimalShelter
from bson.objectid import ObjectId
from uuid import uuid4
from time import perf_counter

shelter = AnimalShelter()

# Create a unique test record
doc = {
    "animal_id": "TEST-" + uuid4().hex,
    "name": "Test Dog",
    "animal_type": "Dog",
    "breed": "Mix",
    "age": 3,
    "age_upon_outcome_in_weeks": 156,
    "outcome_type": "Adoption"
}

# TEST CREATE
print("\n--- CREATE TESTS ---")
ok = shelter.create(doc)
print("Valid insert:", ok)
print("Empty record rejected:", not shelter.create({}))
print("Invalid record rejected:", not shelter.create("Invalid"))
print("Invalid name rejected:", not shelter.create({"name": 123}))
print("Negative age rejected:", not shelter.create({
    "age_upon_outcome_in_weeks": -5
}))

# TEST READ
print("\n--- READ TESTS ---")
records = list(shelter.read({"animal_id": doc["animal_id"]}))
print("Records found:", len(records))
print("Invalid query rejected:", shelter.read("Invalid") == [])

for d in records:
    print("Found:", d.get("name"), d.get("breed"), d.get("age"))

if ok and records:
    record_id = records[0]["_id"]

    # TEST UPDATE
    print("\n--- UPDATE TESTS ---")
    print("Empty query rejected:",
          not shelter.update({}, {"age": 4}))

    print("Invalid identifier rejected:",
          not shelter.update({"_id": "Invalid"}, {"age": 4}))

    print("Empty update rejected:",
          not shelter.update({"_id": record_id}, {}))

    print("Valid update:",
          shelter.update({"_id": record_id}, {"age": 4}))

    updated = list(shelter.read({"_id": record_id}))
    print("Updated age:", updated[0]["age"] if updated else "Not found")

    # TEST INDEXES
    print("\n--- DATABASE INDEXES ---")

    for index in shelter.collection.index_information():
        print("Index:", index)

    # TEST QUERY PERFORMANCE
    print("\n--- QUERY PERFORMANCE ---")

    query = {"animal_id": doc["animal_id"]}

    start = perf_counter()
    list(shelter.collection.find(query).hint([("$natural", 1)]))
    unindexed_time = perf_counter() - start

    start = perf_counter()
    list(shelter.collection.find(query).hint("animal_id_1"))
    indexed_time = perf_counter() - start

    print(f"Collection scan: {unindexed_time:.6f} seconds")
    print(f"Indexed query: {indexed_time:.6f} seconds")

    # TEST DELETE
    print("\n--- DELETE TESTS ---")

    print("Empty query rejected:", not shelter.delete({}))

    print("Invalid identifier rejected:",
          not shelter.delete({"_id": "Invalid"}))

    print("Valid deletion:",
          shelter.delete({"_id": record_id}))

    print("Record successfully removed:",
          len(list(shelter.read({"_id": record_id}))) == 0)

    print("Nonexistent record rejected:",
          not shelter.delete({"_id": ObjectId()}))

else:
    print("Test record unavailable. Remaining tests skipped.")

print("\n--- TESTING COMPLETE ---")