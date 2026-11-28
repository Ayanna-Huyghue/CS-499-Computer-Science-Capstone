import os
from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """CRUD operations for Animal collection in MongoDB"""

    def __init__(self, USER=None, PASS=None):
        # Retrieve MongoDB configuration from environment variables
        self.client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/"))
        self.database = self.client[os.getenv("MONGO_DATABASE", "AAC")]
        self.collection = self.database[os.getenv("MONGO_COLLECTION", "animals")]

        # Create indexes for frequently searched fields
        self.collection.create_index("animal_id")
        self.collection.create_index("animal_type")
        self.collection.create_index("breed")

    # Validate animal record fields
    def validate_data(self, data):
        if not isinstance(data, dict) or not data:
            return False

        # Validate text fields when provided
        text_fields = ["animal_id", "animal_type", "breed", "name"]

        for field in text_fields:
            if field in data:
                if not isinstance(data[field], str) or not data[field].strip():
                    return False

        # Validate animal age when provided
        if "age_upon_outcome_in_weeks" in data:
            age = data["age_upon_outcome_in_weeks"]
            if isinstance(age, bool) or not isinstance(age, (int, float)) or age < 0:
                return False

        return True

    # Validate the record identifier for update and delete
    def validate_query(self, query):
        if not isinstance(query, dict) or not query:
            return False

        if "_id" not in query:
            return False

        return isinstance(query["_id"], ObjectId)

    # CREATE
    def create(self, data):
        if not self.validate_data(data):
            return False

        result = self.collection.insert_one(data)
        return result.acknowledged

    # READ
    def read(self, query):
        if query is None:
            query = {}

        if not isinstance(query, dict):
            return []

        return self.collection.find(query)

    # UPDATE
    def update(self, query, new_values):
        if not self.validate_query(query):
            return False

        if not self.validate_data(new_values):
            return False

        # Prevent modification of the MongoDB record identifier
        if "_id" in new_values:
            return False

        result = self.collection.update_one(
            query, {"$set": new_values}
        )

        return result.acknowledged and result.matched_count == 1

    # DELETE
    def delete(self, query):
        if not self.validate_query(query):
            return False

        result = self.collection.delete_one(query)

        return result.acknowledged and result.deleted_count == 1