# SIGEP - Prototipo académico

Este prototipo acompaña el informe del proyecto final de Lenguajes de Programación.

## Archivos
- `main.py`: programación funcional y multiparadigma en Python.
- `sigep_logic.pl`: hechos y reglas de programación lógica en Prolog.

## 1. Ejecutar Python
Requiere Python 3.10 o superior. Desde la carpeta del proyecto, ejecutar:

```bash
python main.py
```

La ejecución realiza verificaciones automáticas y muestra un resumen de dos colaboradores ficticios.

## 2. Ejecutar Prolog
Instalar SWI-Prolog desde https://www.swi-prolog.org/download/stable

Abrir una terminal en la carpeta del proyecto y ejecutar:

```bash
swipl -s sigep_logic.pl
```

Luego probar estas consultas:

```prolog
?- meta_cumplida(operaciones).
?- meta_pendiente(monto).
?- meta_cumplida(monto).
```

Resultados esperados: `true`, `true` y `false`, respectivamente.

## Alcance
Es un prototipo académico de consola. Utiliza datos ficticios y no incorpora base de datos, autenticación, interfaz web ni conexión con sistemas financieros reales.
