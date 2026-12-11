from pymongo import MongoClient

class AnimalShelter(object):
    """CRUD operations for Animal collection in MongoDB"""

    def __init__(self, USER=None, PASS=None):
        # connect to local server (Windows service on port 27017)
        self.client = MongoClient("mongodb://localhost:27017/")
        self.database = self.client["AAC"]
        self.collection = self.database["animals"]

    # CREATE
    def create(self, data):
        if not isinstance(data, dict) or not data:
            return False
        result = self.collection.insert_one(data)
        return result.acknowledged

    # READ
    def read(self, query):
        if query is None:
            query = {}
        return self.collection.find(query)

    # UPDATE
    def update(self, query, new_values):
        if not isinstance(query, dict) or not isinstance(new_values, dict):
            return False
        result = self.collection.update_many(query, {"$set": new_values})
        return result.acknowledged

    # DELETE
    def delete(self, query):
        if not isinstance(query, dict):
            return False
        result = self.collection.delete_many(query)
        return result.acknowledged
