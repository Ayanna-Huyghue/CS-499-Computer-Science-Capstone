from animal_shelter import AnimalShelter

shelter = AnimalShelter()

doc = {"name": "Test Dog", "breed": "Mix", "age": 3, "outcome_type": "Adoption"}

ok = shelter.create(doc)
print("Insert OK:", ok)

for d in shelter.read({"name": "Test Dog"}):
    print("Found:", d.get("name"), d.get("breed"), d.get("age"))
