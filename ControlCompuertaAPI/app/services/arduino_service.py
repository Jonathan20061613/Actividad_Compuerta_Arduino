import threading
import time
import serial


from app.config.settings import settings




class ArduinoService:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._serial: serial.Serial | None = None
        self._estado: str = "CERRADA"
        self._angulo: int = settings.ANGULO_CERRADO


    def _asegurar_conexion(self) -> serial.Serial:
        if self._serial is None or not self._serial.is_open:
            self._serial = serial.Serial(
                port=settings.ARDUINO_PORT,
                baudrate=settings.BAUD_RATE,
                timeout=settings.SERIAL_TIMEOUT,
            )
            time.sleep(2)
            self._serial.reset_input_buffer()
        return self._serial


    def cerrar_conexion(self) -> None:
        with self._lock:
            self._cerrar_conexion_interna()


    def _cerrar_conexion_interna(self) -> None:
        if self._serial is not None and self._serial.is_open:
            self._serial.close()
        self._serial = None


    def obtener_estado(self) -> dict:
        with self._lock:
            conectado = self._serial is not None and self._serial.is_open
            return {
                "estado": self._estado,
                "angulo": self._angulo,
                "puerto": settings.ARDUINO_PORT,
                "conectado": conectado,
            }


    def abrir(self) -> dict:
        with self._lock:
            try:
                conn = self._asegurar_conexion()
                conn.reset_input_buffer()
                conn.write(b"A")
                time.sleep(0.1)
                respuesta_raw = conn.readline().decode("utf-8", errors="ignore").strip()


                self._estado = "ABIERTA"
                self._angulo = settings.ANGULO_ABIERTO


                return {
                    "estado": self._estado,
                    "angulo": self._angulo,
                    "respuesta_arduino": respuesta_raw or "ABIERTA",
                }
            except serial.SerialException as exc:
                self._cerrar_conexion_interna()
                raise RuntimeError(f"Error de comunicación serial al abrir: {exc}") from exc


    def cerrar(self) -> dict:
        with self._lock:
            try:
                conn = self._asegurar_conexion()
                conn.reset_input_buffer()
                conn.write(b"C")
                time.sleep(0.1)
                respuesta_raw = conn.readline().decode("utf-8", errors="ignore").strip()


                self._estado = "CERRADA"
                self._angulo = settings.ANGULO_CERRADO


                return {
                    "estado": self._estado,
                    "angulo": self._angulo,
                    "respuesta_arduino": respuesta_raw or "CERRADA",
                }
            except serial.SerialException as exc:
                self._cerrar_conexion_interna()
                raise RuntimeError(f"Error de comunicación serial al cerrar: {exc}") from exc




arduino_service = ArduinoService()