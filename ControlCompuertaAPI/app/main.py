from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from app.config.settings import settings
from app.routes.compuerta_routes import router as compuerta_router
from app.services.arduino_service import arduino_service




@asynccontextmanager
async def lifespan(_: FastAPI):
    yield
    arduino_service.cerrar_conexion()




app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API REST para controlar el dispensador automático de comida para mascotas mediante Arduino y puerto serial.",
    lifespan=lifespan,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(compuerta_router)




@app.get("/", tags=["Salud"])
def root():
    return {"status": True, "mensaje": "API activa", "docs": "/docs"}