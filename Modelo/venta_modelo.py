from Modelo.conexion import Conexion
from bson.objectid import ObjectId
from datetime import datetime

class Venta_modelo:
    def __init__(self):
        self.db = Conexion.get_db()
        self.col_ventas = self.db['ventas_publico']
        self.col_compras = self.db['compras_inventario']

    def registrar_compra_inventario(self, marca, cantidad, costo_total):
        doc = {
            "tipo": "COMPRA", "marca": marca, "cantidad": int(cantidad),
            "costo_total": float(costo_total), "fecha": datetime.now()
        }
        return self.col_compras.insert_one(doc)

    def registrar_venta_publico(self, cliente, punto, carrito, total, abono):
        saldo = float(total) - float(abono)
        doc = {
            "cliente": cliente, "punto_entrega": punto, "items": carrito,
            "total": float(total), "pagado": float(abono), "saldo": saldo,
            "estado": "PAGADO" if saldo <= 0.01 else "PENDIENTE", "fecha": datetime.now()
        }
        return self.col_ventas.insert_one(doc)

    def consultar_stock(self, nombre_marca):
        compra_total = list(self.col_compras.aggregate([
            {"$match": {"marca": nombre_marca}},
            {"$group": {"_id": "$marca", "total": {"$sum": "$cantidad"}}}
        ]))
        venta_total = list(self.col_ventas.aggregate([
            {"$unwind": "$items"}, {"$match": {"items.marca": nombre_marca}},
            {"$group": {"_id": "$items.marca", "total": {"$sum": "$items.cantidad"}}}
        ]))
        s_compra = compra_total[0]['total'] if compra_total else 0
        s_venta = venta_total[0]['total'] if venta_total else 0
        return s_compra - s_venta

    def agregar_abono(self, id_venta, monto):
        venta = self.col_ventas.find_one({"_id": ObjectId(id_venta)})
        if not venta: return
        n_pagado = venta['pagado'] + float(monto)
        n_saldo = max(0, venta['total'] - n_pagado)
        return self.col_ventas.update_one(
            {"_id": ObjectId(id_venta)},
            {"$set": {"pagado": n_pagado, "saldo": n_saldo,
                      "estado": "PAGADO" if n_saldo <= 0.01 else "PENDIENTE"}}
        )

    def obtener_ventas(self): return list(self.col_ventas.find().sort("fecha", -1))
    def eliminar_venta(self, id_v): return self.col_ventas.delete_one({"_id": ObjectId(id_v)})

    def obtener_datos_stats(self, periodo):
        formatos = {"Semanal": "%V", "Mensual": "%Y-%m", "Anual": "%Y"}
        formato = formatos.get(periodo, "%Y-%m")
        pipeline = [
            {"$group": {"_id": {"$dateToString": {"format": formato, "date": "$fecha"}},
                        "ingresos": {"$sum": "$total"}}},
            {"$sort": {"_id": 1}}
        ]
        return list(self.col_ventas.aggregate(pipeline))