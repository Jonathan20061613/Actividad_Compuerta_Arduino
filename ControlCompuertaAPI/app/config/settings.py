import os




class Settings:
    APP_NAME: str = "API Dispensador Automático de Comida para Mascotas"
    APP_VERSION: str = "1.0.0"
    ARDUINO_PORT: str = os.getenv("ARDUINO_PORT", "COM8")
    BAUD_RATE: int = int(os.getenv("ARDUINO_BAUD_RATE", "9600"))
    SERIAL_TIMEOUT: float = 2.0
    ANGULO_ABIERTO: int = 90
    ANGULO_CERRADO: int = 0




settings = Settings()