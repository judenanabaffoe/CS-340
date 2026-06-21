from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    # Modified __init__ to accept username and password arguments
    def __init__(self, username, password):
        # Connection Variables
        USER = username    # <-- Now uses the variable passed from Dash
        PASS = password    # <-- Now uses the variable passed from Dash
        HOST = 'localhost' # Ensure this matches your environment (e.g., localhost vs nv-desktop-services.apporto.com)
        PORT = 27017       # Ensure this matches your environment
        DB = 'aac'
        COL = 'animals'
        
        # Initialize Connection
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT))
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Implement the C in CRUD
    def create(self, data):
        if data is not None:
            insert_result = self.collection.insert_one(data)
            # Return True if successful, else False
            return True if insert_result.acknowledged else False
        else:
            raise Exception("Nothing to save, because data parameter is empty")

    # Implement the R in CRUD
    def read(self, query):
        if query is not None:
            cursor = self.collection.find(query)
            return list(cursor)
        else:
            raise Exception("Nothing to search, because query parameter is empty")

    # Implement the U in CRUD
    def update(self, query, update_data):
        if query is not None and update_data is not None:
            update_result = self.collection.update_many(query, {"$set": update_data})
            return update_result.modified_count
        else:
            raise Exception("Nothing to update, because query or update_data parameter is empty")

    # Implement the D in CRUD
    def delete(self, query):
        if query is not None:
            delete_result = self.collection.delete_many(query)
            return delete_result.deleted_count
        else:
            raise Exception("Nothing to delete, because query parameter is empty")