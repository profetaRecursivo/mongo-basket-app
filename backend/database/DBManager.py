import tomllib
from pymongo import MongoClient
import random
class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class DBManager(metaclass=SingletonMeta):
    def __init__(self, config_file="credential.toml"):
        with open(config_file, "rb") as f:
            data = tomllib.load(f)
            cfg = data["mongo"]

        host = cfg["host"]
        port = cfg["port"]
        user = cfg["user"]
        password = cfg["password"]
        auth_db = cfg.get("auth_db", "admin")
        db_name = cfg["database"]
        uri = f"mongodb://{user}:{password}@{host}:{port}/{auth_db}"
        self.client = MongoClient(uri)
        self.db = self.client[db_name]

    def get_db(self):
        return self.db
    def get_collection(self, name):
        return self.db[name]
    def get_pid(self):
        return random.randrange(1, 10000000000) 
    def close(self):
        self.client.close()