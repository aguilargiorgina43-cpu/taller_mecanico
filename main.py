from fastapi import FastAPI
from presentacion.cliente_controller import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def root():
    return {"mensaje": "API Taller Mecánico funcionando"}
