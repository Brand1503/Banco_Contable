"""
Punto de entrada principal de la aplicación contable para Grupo de Ahorros.
Inicializa automáticamente el esquema SQLite (3FN) y abre la ventana PySide6.
"""

import os
import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from src.database.init_db import init_database
from src.ui.main_window import MainWindow


def main() -> None:
    # 0. Configurar soporte High-DPI / Screen Scaling para Windows al 125% y 150%
    os.environ.setdefault("QT_ENABLE_HIGHDPI_SCALING", "1")
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    # 1. Asegurar que la base de datos SQLite y sus tablas existan en data/contable_ahorros.db
    init_database()

    # 2. Iniciar aplicación gráfica PySide6
    app = QApplication(sys.argv)
    app.setApplicationName("Sistema Contable Grupo de Ahorros")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

