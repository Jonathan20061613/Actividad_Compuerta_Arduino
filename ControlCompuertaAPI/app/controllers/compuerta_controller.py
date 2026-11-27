import asyncio
from fastapi import HTTPException, status


from app.services.arduino_service import arduino_service




class CompuertaController:
    @staticmethod
    def consultar_estado() -> dict:
        datos = arduino_service.obtener_estado()
        return {
            "status": True,
            "mensaje": "Estado actual de la compuerta consultado correctamente",
            "data": datos,
            "error": None,
        }


    @staticmethod
    def abrir_compuerta() -> dict:
        try:
            datos = arduino_service.abrir()
            return {
                "status": True,
                "mensaje": "Orden de apertura enviada correctamente",
                "data": datos,
                "error": None,
            }
        except RuntimeError as exc:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail={"status": False, "mensaje": "Arduino no disponible", "error": str(exc)},
            ) from exc


    @staticmethod
    def cerrar_compuerta() -> dict:
        try:
            datos = arduino_service.cerrar()
            return {
                "status": True,
                "mensaje": "Orden de cierre enviada correctamente",
                "data": datos,
                "error": None,
            }
        except RuntimeError as exc:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail={"status": False, "mensaje": "Arduino no disponible", "error": str(exc)},
            ) from exc


    @staticmethod
    async def abrir_por_segundos(segundos: int) -> dict:
        if segundos < 1 or segundos > 60:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "status": False,
                    "mensaje": "El tiempo debe estar entre 1 y 60 segundos",
                    "error": "INVALID_SECONDS_RANGE",
                },
            )


        try:
            arduino_service.abrir()
            await asyncio.sleep(segundos)
            datos_cierre = arduino_service.cerrar()


            return {
                "status": True,
                "mensaje": f"Compuerta abierta durante {segundos} segundo(s) y cerrada automáticamente",
                "data": {
                    "segundos": segundos,
                    "estado_final": datos_cierre["estado"],
                    "angulo_final": datos_cierre["angulo"],
                },
                "error": None,
            }
        except RuntimeError as exc:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail={"status": False, "mensaje": "Error durante la apertura temporizada", "error": str(exc)},
            ) from exc




compuerta_controller = CompuertaController()