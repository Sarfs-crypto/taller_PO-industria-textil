import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from controladores import inicializar_base_datos_textil
from vistas import VentanaPrincipalTextil

if __name__ == "__main__":
    print("=" * 60)
    print("🧵 TEXTILPRO - Sistema de Gestión Textil")
    print("=" * 60)
    print("MÓDULOS:")
    print("  ✅ 1. modelos.py      (POO + Encapsulación)")
    print("  ✅ 2. vistas.py       (Interfaz Tkinter)")
    print("  ✅ 3. controladores.py (Lógica de negocio)")
    print("  ✅ 4. utilidades.py    (Validaciones)")
    print("=" * 60)

    if inicializar_base_datos_textil():
        print("✅ Base de datos inicializada")
    else:
        print("⚠️  Error en base de datos")

    print("🚀 Iniciando interfaz gráfica...")
    app = VentanaPrincipalTextil()
    app.iniciar()