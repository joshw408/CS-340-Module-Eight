# CRUD Python Module for Austin Animal Center database

from pymongo import MongoClient


class AnimalShelter(object):
    """CRUD operations for the Animal collection in MongoDB"""

    def __init__(self):
        # Connection Variables
        USER = 'aacuser'
        PASS = 'password123'
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        # Initialize Connection
        self.client = MongoClient(
            'mongodb://%s:%s@%s:%d/?authSource=admin' %
            (USER, PASS, HOST, PORT)
        )
        self.database = self.client[DB]
        self.collection = self.database[COL]

    # Create method to implement the C in CRUD
    def create(self, data):
        try:
            if data is not None:
                result = self.collection.insert_one(data)
                return True if result.acknowledged else False
            else:
                return False
        except Exception:
            return False

    # Read method to implement the R in CRUD
    def read(self, query):
        try:
            if query is not None:
                result = self.collection.find(query)
                return list(result)
            else:
                return []
        except Exception:
            return []

    # Update method to implement the U in CRUD
    def update(self, query, new_values):
        try:
            if query is not None and new_values is not None:
                result = self.collection.update_many(query, {"$set": new_values})
                return result.modified_count
            else:
                return 0
        except Exception:
            return 0

    # Delete method to implement the D in CRUD
    def delete(self, query):
        try:
            if query is not None:
                result = self.collection.delete_many(query)
                return result.deleted_count
            else:
                return 0
        except Exception:
            return 0