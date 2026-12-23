# Sistema Contable GACL - Administración de Grupo de Ahorros ($ COP)

Software contable de escritorio para Windows desarrollado en **Python + PySide6 + SQLite (3FN)**, diseñado específicamente para administrar un **Grupo de Ahorros y Crédito Local (GACL / Banquito Comunal)** en moneda colombiana (**`$ COP`**), operando de forma 100% local y sin necesidad de internet.

---

## 1. Características y Módulos del Sistema

1. **🏠 Dashboard Principal** (`src/ui/views/dashboard_view.py`):
   * Tarjetas visuales con **Integrantes Activos**, **Dinero Disponible en Caja** (separado del capital prestado), **Capital Prestado por Cobrar**, **Intereses Recaudados vs Pendientes** y **Fondo Social Disponible**.
   * Paneles automáticos de alertas para **Préstamos Vencidos / en Mora** y **Cobros Programados en la Reunión Actual**.
2. **👥 Módulo de Integrantes** (`src/ui/views/integrantes_view.py`):
   * Registro, edición y búsqueda en tiempo real por identificación, nombre, teléfono o dirección.
   * Cambio de estado (`ACTIVO`, `INACTIVO`, `RETIRADO`) conservando intacto todo el historial contable.
   * **Perfil Individual del Socio** con saldos de acciones, fondo social, préstamos, sobrepréstamos y multas en `$ COP`.
3. **⚙️ Módulo de Configuración Anual** (`src/ui/views/configuracion_view.py`):
   * Configuración de parámetros por ciclo anual (por defecto: **Acción `$ 10.000 COP`**, **Fondo Social `$ 5.000 COP`**, **Interés `3%`**).
   * Inmutabilidad histórica: los cambios en un año nuevo no modifican años ni transacciones anteriores.
4. **📅 Módulo de Reuniones Quincenales y Ahorros** (`src/ui/views/reuniones_ahorros_view.py`):
   * Generador automático de reuniones quincenales (**un domingo sí y otro no**, cada 14 días).
   * Planilla rápida de integrantes por reunión para registrar **Compra de Acciones** (multiplicando automáticamente por el valor configurado ese año) y **Pago de Fondo Social**.
5. **🏦 Módulo de Préstamos y Sobrepréstamos** (`src/ui/views/prestamos_view.py`):
   * **Préstamos Normales**: Duración exacta de **8 reuniones** posteriores al desembolso.
   * **Sobrepréstamos**: Duración exacta de **2 reuniones** posteriores al desembolso.
   * **Control de Intereses**: Se cobran **cada 2 reuniones** (`R+2, R+4, R+6, R+8` para préstamos; `R+2` para sobrepréstamos).
   * **Tabla de Control Automático**: Clasifica en vivo quién **DEBE PAGAR HOY**, quién está **EN MORA**, quién está **AL DÍA** y quién ya tiene el crédito **PAGADO**, permitiendo registrar **Abonos a Capital** y **Pagos de Intereses** por separado.
6. **📊 Módulo de Caja y Movimientos** (`src/ui/views/caja_view.py`):
   * Libro mayor centralizado de ingresos y egresos, arqueo de caja por reunión o año completo y registro de gastos operativos, actividades o multas.
7. **🏆 Módulo de Liquidación Anual y Backups** (`src/ui/views/liquidacion_view.py`):
   * Cálculo automático de la ganancia por cada acción ahorrada y el neto a entregar a cada socio al cierre del año.
   * Copias de seguridad (`Backups`) en un clic dentro de `data/backups/`.
8. **📑 Centro de Reportes y Exportación (`.xlsx` y `.pdf`)** (`src/ui/views/reportes_view.py`):
   * Consolida el **Estado de Caja**, **Balance General** y **Estado de Cuenta Individual**, con exportación directa a **Excel (`.xlsx`)** y **PDF (`.pdf`)**.

---

## 2. Ejecución y Empaquetado en Windows

* **Ejecutable autónomo listo para usar**:
  * `dist\BanquitoContable.exe`
* **Ejecutar desde código fuente**:
  ```powershell
  .\.venv\Scripts\python.exe main.py
  ```
* **Ejecutar pruebas unitarias y de integración**:
  ```powershell
  .\.venv\Scripts\python.exe -m unittest discover -s tests -v
  ```
* **Recompilar el ejecutable `.exe`**:
  ```powershell
  .\build_exe.bat
  ```

