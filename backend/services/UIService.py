from backend.database.DBManager import DBManager

class UIService:
    def __init__(self, user):
        self.db = DBManager()
        self.user = user

    def get_ui_ids(self) -> dict:
        try:
            users = self.db.get_collection("UserN")
            uis = self.db.get_collection("UI")
            user_doc = users.find_one({"user":self.user})
            if not user_doc:
                return {"success":False, "ui_ids":[], "error":"Usuario no encontrado"}
            funciones_usuario = user_doc.get("funciones", [])
            if not funciones_usuario:
                return {"success":True, "ui_ids":[]}
            visibles = []
            for ui_doc in uis.find({}, {"_id": 0, "nombre": 1, "requerido_por_la_funcion": 1}):
                requeridas = ui_doc.get("requerido_por_la_funcion", [])
                if any(func in funciones_usuario for func in requeridas):
                    visibles.append(ui_doc["nombre"])
            return {"success":True, "ui_ids":sorted(visibles)}
        except Exception as e:
            return {"success":False, "ui_ids":[],"error":str(e)}
        

    