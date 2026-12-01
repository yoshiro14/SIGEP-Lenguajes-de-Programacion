"""
SIGEP - Prototipo académico
Demuestra programación funcional y multiparadigma con Python.
"""

# -------------------------
# 1. PROGRAMACIÓN FUNCIONAL
# -------------------------
def porcentaje_cumplimiento(ejecutado, proyectado):
    """Calcula el porcentaje sin modificar los datos recibidos."""
    if proyectado <= 0:
        return 0.0
    return round((ejecutado / proyectado) * 100, 2)


def diferencia(ejecutado, proyectado):
    """Devuelve cuánto falta para alcanzar la proyección."""
    return round(proyectado - ejecutado, 2)


def totalizar(registros, campo):
    """Suma un campo de una colección de registros."""
    return sum(registro[campo] for registro in registros)


# -------------------------
# 2. PROGRAMACIÓN MULTIPARADIGMA
# -------------------------
class RegistroDiario:
    """Representa el ejecutado y la proyección de un colaborador."""

    def __init__(self, colaborador, fecha, ejecutado, proyectado, operaciones):
        self.colaborador = colaborador
        self.fecha = fecha
        self.ejecutado = float(ejecutado)
        self.proyectado = float(proyectado)
        self.operaciones = int(operaciones)

    def cumplimiento(self):
        return porcentaje_cumplimiento(self.ejecutado, self.proyectado)

    def estado_meta(self):
        return "Cumplida" if self.ejecutado >= self.proyectado else "Pendiente"

    def como_diccionario(self):
        return {
            "colaborador": self.colaborador,
            "fecha": self.fecha,
            "ejecutado": self.ejecutado,
            "proyectado": self.proyectado,
            "operaciones": self.operaciones,
        }


def validar_registro(registro):
    """Validación básica de los datos ingresados."""
    if not registro.colaborador.strip():
        raise ValueError("El nombre del colaborador es obligatorio.")
    if registro.ejecutado < 0 or registro.proyectado < 0:
        raise ValueError("Los montos no pueden ser negativos.")
    if registro.operaciones < 0:
        raise ValueError("El número de operaciones no puede ser negativo.")
    return True


def mostrar_resumen(registros):
    print("\n=== RESUMEN SIGEP ===")
    for registro in registros:
        validar_registro(registro)
        print(
            f"{registro.colaborador} | {registro.fecha} | "
            f"Ejecutado: S/ {registro.ejecutado:,.2f} | "
            f"Proyección: S/ {registro.proyectado:,.2f} | "
            f"Cumplimiento: {registro.cumplimiento():.2f}% | "
            f"Estado: {registro.estado_meta()}"
        )

    datos = [r.como_diccionario() for r in registros]
    print(f"Total ejecutado: S/ {totalizar(datos, 'ejecutado'):,.2f}")
    print(f"Total proyectado: S/ {totalizar(datos, 'proyectado'):,.2f}")


def ejecutar_pruebas():
    # Casos de prueba básicos vinculados al informe.
    assert porcentaje_cumplimiento(4000, 5000) == 80.0
    assert diferencia(4000, 5000) == 1000
    assert porcentaje_cumplimiento(0, 0) == 0.0

    r1 = RegistroDiario("Colaborador A", "30/11/2026", 4000, 5000, 8)
    r2 = RegistroDiario("Colaborador B", "30/11/2026", 3000, 3000, 6)
    assert validar_registro(r1)
    assert r1.estado_meta() == "Pendiente"
    assert r2.estado_meta() == "Cumplida"
    assert totalizar([r1.como_diccionario(), r2.como_diccionario()], "ejecutado") == 7000

    try:
        validar_registro(RegistroDiario("Colaborador C", "30/11/2026", -10, 100, 1))
    except ValueError:
        pass
    else:
        raise AssertionError("La validación debía rechazar un monto negativo.")

    print("Pruebas Python: 8 verificaciones superadas.")


if __name__ == "__main__":
    ejecutar_pruebas()
    registros_demo = [
        RegistroDiario("Colaborador A", "30/11/2026", 4000, 5000, 8),
        RegistroDiario("Colaborador B", "30/11/2026", 3000, 3000, 6),
    ]
    mostrar_resumen(registros_demo)
