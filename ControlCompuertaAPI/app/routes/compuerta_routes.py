from fastapi import APIRouter, Path


from app.controllers.compuerta_controller import compuerta_controller


router = APIRouter(tags=["Compuerta"])




@router.get("/estado", summary="Consultar el estado actual de la compuerta")
def get_estado():
    return compuerta_controller.consultar_estado()




@router.post("/abrir", summary="Abrir la compuerta")
def post_abrir():
    return compuerta_controller.abrir_compuerta()




@router.post("/cerrar", summary="Cerrar la compuerta")
def post_cerrar():
    return compuerta_controller.cerrar_compuerta()




@router.post("/abrir/{segundos}", summary="Abrir la compuerta durante el tiempo indicado y cerrarla automáticamente")
async def post_abrir_segundos(
    segundos: int = Path(..., ge=1, le=60, description="Segundos que permanecerá abierta (ejemplo: 3)")
):
    return await compuerta_controller.abrir_por_segundos(segundos)