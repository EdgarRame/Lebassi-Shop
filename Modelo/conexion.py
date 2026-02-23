import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

class Conexion:
    _client = None
    _db = None

    @classmethod
    def get_db(cls):
        if cls._client is None:
            uri = os.getenv("MONGO")
            cls._client = MongoClient(uri)
            cls._db = cls._client['LebassiShop']
        return cls._db