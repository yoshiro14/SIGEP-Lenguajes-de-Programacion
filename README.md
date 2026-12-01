# SIGEP - Sistema de Gestión de Ejecutado y Proyección Diaria

**Prototipo académico | Lenguajes de Programación**

SIGEP es un prototipo académico que permite representar el registro y seguimiento de montos ejecutados y proyectados de colaboradores, aplicando programación funcional, lógica y multiparadigma.

## 📁 Archivos del proyecto

| Archivo | Descripción |
|---|---|
| `main.py` | Funciones, clases, validaciones y pruebas en Python. |
| `interfaz.py` | Interfaz gráfica desarrollada con Tkinter. |
| `sigep_logic.pl` | Hechos y reglas de programación lógica en Prolog. |
| `salida_prueba_python.txt` | Evidencia de las pruebas de Python. |

## 🖥️ 1. Interfaz gráfica

La interfaz de SIGEP permite:

- Registrar el nombre del colaborador.
- Ingresar montos ejecutados y proyectados.
- Registrar el número de operaciones.
- Calcular el porcentaje de cumplimiento.
- Identificar metas cumplidas y pendientes.
- Visualizar el historial y los totales acumulados.

**Para ejecutar la interfaz:**

```bash
python interfaz.py
```

## 🐍 2. Ejecutar Python

**Requisito:** Python 3.10 o superior.

Ejecutar desde la carpeta del proyecto:

```bash
python main.py
```

El programa realiza ocho verificaciones automáticas y muestra un resumen de dos colaboradores ficticios.

## 🔎 3. Ejecutar Prolog

Instalar [SWI-Prolog](https://www.swi-prolog.org/download/stable).

Ejecutar:

```bash
swipl -s sigep_logic.pl
```

Realizar las siguientes consultas:

```prolog
?- meta_cumplida(operaciones).
?- meta_pendiente(monto).
?- meta_cumplida(monto).
```

**Resultados esperados:** `true`, `true` y `false`, respectivamente.

Para salir:

```prolog
halt.
```

## 🧩 4. Paradigmas de programación

- **Programación funcional:** funciones para realizar cálculos y operaciones reutilizables.
- **Programación lógica:** representación de hechos y reglas mediante Prolog.
- **Programación multiparadigma:** combinación de funciones, clases, objetos y estructuras de datos en Python.

## ⚙️ 5. Alcance y limitaciones

SIGEP es un prototipo académico con ejecución por consola y una interfaz gráfica de escritorio.

Utiliza datos ficticios. No incorpora base de datos, autenticación, interfaz web ni conexión con sistemas financieros reales. Las demostraciones de Python y Prolog funcionan de manera independiente.
