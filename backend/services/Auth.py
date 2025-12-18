from backend.database.DBManager import DBManager
import hashlib

class Auth:
    def __init__(self):
        self.db = DBManager()

    def _hash(self, raw: str) -> str:
        return hashlib.sha256(raw.encode('utf-8')).hexdigest()
    def login(self, username: str, password: str) -> dict:
        session = self.db.get_db()
        users = session.get_collection("UserN")
        doc = users.find_one({"user":username})
        if not doc:
            return {"success":False, "error":"Credenciales Invalidas"}
        stored = doc.get("password", "")
        hasheado = self._hash(password)
        if stored != hasheado:
            return {"success": False, "error":"Credenciales Invalidas"}
        self.create_session(doc)
        return {"success":True, "user":username}        

    def logout(self, user):
        # sesion = self.db.get_collection('Sesion')
        # sesion.update_many({"user":user}, {"$set":{"active":False}})
        #TODO crear la sesion en mongo xd
        pass

    def create_session(self, user_doc):
        # sesiones = self.db.get_collection("Sesion")
        # sesiones.insert_one({"PID":self.db.get_pid(), "user":user_doc["user"], "active":True})
        pass


if __name__ == "__main__":
    auth = Auth()
    result = auth.login("gordonfreeman", 'freeman')
    if result["success"]:
        print("se logro")
    else:
        print(result["error"])