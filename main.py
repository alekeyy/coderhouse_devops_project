from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="API CRUD Productos", version="1.0.0")

# Modelo de datos
class Producto(BaseModel):
    id: int
    nombre: str
    precio: float
    descripcion: Optional[str] = None

# Base de datos simulada en memoria
db_productos = []

# --- ENDPOINTS DE INFRAESTRUCTURA ---
@app.get("/health", tags=["Infraestructura"])
def health_check():
    """Endpoint para que Kubernetes sepa que la app está viva."""
    return {"status": "ok"}

# --- ENDPOINTS CRUD ---
@app.get("/productos", response_model=List[Producto], tags=["Productos"])
def obtener_productos():
    return db_productos

@app.post("/productos", response_model=Producto, tags=["Productos"])
def crear_producto(producto: Producto):
    for p in db_productos:
        if p.id == producto.id:
            raise HTTPException(status_code=400, detail="El ID ya existe")
    db_productos.append(producto)
    return producto

@app.get("/productos/{producto_id}", response_model=Producto, tags=["Productos"])
def obtener_producto(producto_id: int):
    for p in db_productos:
        if p.id == producto_id:
            return p
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.put("/productos/{producto_id}", response_model=Producto, tags=["Productos"])
def actualizar_producto(producto_id: int, producto_actualizado: Producto):
    for index, p in enumerate(db_productos):
        if p.id == producto_id:
            db_productos[index] = producto_actualizado
            return producto_actualizado
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.delete("/productos/{producto_id}", tags=["Productos"])
def eliminar_producto(producto_id: int):
    for index, p in enumerate(db_productos):
        if p.id == producto_id:
            del db_productos[index]
            return {"mensaje": "Producto eliminado"}
    raise HTTPException(status_code=404, detail="Producto no encontrado")