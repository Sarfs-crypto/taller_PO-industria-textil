import re
from datetime import datetime


class Validaciones:
    @staticmethod
    def validar_email(email):
        if not email: return True
        return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email) is not None

    @staticmethod
    def validar_telefono(tel):
        if not tel: return True
        return tel.isdigit() and len(tel) >= 7

    @staticmethod
    def validar_fecha(fecha):
        try:
            datetime.strptime(fecha, '%Y-%m-%d')
            return True
        except:
            return False


class Logger:
    @staticmethod
    def log_evento(accion):
        try:
            with open("log.txt", "a", encoding="utf-8") as f:
                f.write(f"[{datetime.now()}] {accion}\n")
        except:
            pass