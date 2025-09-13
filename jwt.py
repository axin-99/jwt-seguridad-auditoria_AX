#!/usr/bin/env python3
"""
Versión SENCILLA (con input de clave en consola)
Requisitos: PyJWT (instalar con: pip install PyJWT)

Demuestra:
  1) Crear JWT HS256 con exp MUY corto
  2) Validar pidiendo al usuario que ingrese la clave (primero la correcta)
  3) Validar de nuevo pidiendo otra clave (puede ser incorrecta)
  4) Esperar y validar expirado (con la clave correcta)
Incluye: carnet, nombre, curso, sección
"""

import time
from datetime import datetime, timedelta, timezone
import jwt  # PyJWT

# ================== DATOS DEL ESTUDIANTE (PERSONALIZADOS) ==================
CARNET = "1990-19-19545"
NOMBRE = "Andy Fernando Xinico Aju"
CURSO = "seguridad y auditoria de sistemas"
SECCION = "A"
ISSUER = "UMG-SegAud"

# Clave secreta correcta (solo tú la sabes)
SECRET_OK = "ClaveSecreta.SuperSegura.2025"

TTL_SEGUNDOS = 3  # exp MUY corto


def crear_jwt() -> str:
    ahora = datetime.now(timezone.utc)
    payload = {
        "carnet": CARNET,
        "nombre": NOMBRE,
        "curso": CURSO,
        "seccion": SECCION,
        "iat": int(ahora.timestamp()),
        "exp": int((ahora + timedelta(seconds=TTL_SEGUNDOS)).timestamp()),
        "iss": ISSUER,
    }
    token = jwt.encode(payload, SECRET_OK, algorithm="HS256")
    return token


def validar_jwt(token: str, secret: str, titulo: str) -> None:
    print("\n" + "=" * 70)
    print(titulo)
    print("=" * 70)
    try:
        datos = jwt.decode(token, secret, algorithms=["HS256"], options={"require": ["exp", "iat", "iss"]})
        print("Validación EXITOSA\n")
        print(f"  Carnet : {datos.get('carnet')}")
        print(f"  Nombre : {datos.get('nombre')}")
        print(f"  Curso  : {datos.get('curso')}")
        print(f"  Sección: {datos.get('seccion')}")
        print(f"  iat    : {datos.get('iat')}")
        print(f"  exp    : {datos.get('exp')}")
        print(f"  iss    : {datos.get('iss')}")
    except jwt.ExpiredSignatureError:
        print("Error: Token EXPIRADO (exp superado)")
    except jwt.InvalidSignatureError:
        print("Error: Firma inválida (clave secreta incorrecta o token alterado)")
    except jwt.InvalidTokenError as e:
        print("Error de token:", e)


def main() -> None:
    print("1) Creando JWT (HS256, exp corto)\n")
    token = crear_jwt()
    print("Token JWT:\n", token)

    # Primer intento (usuario debería ingresar la clave correcta)
    clave1 = input("\nIngresa una clave para validar el token: ")
    validar_jwt(token, clave1, "2) Validación con la clave ingresada")

    # Segundo intento (usuario puede probar con otra clave incorrecta o repetir la misma)
    clave2 = input("\nIngresa OTRA clave para volver a validar el token: ")
    validar_jwt(token, clave2, "3) Segunda validación con la nueva clave")

    # Esperar a que expire
    espera = TTL_SEGUNDOS + 2
    print(f"\nEsperando {espera} segundos para forzar expiración…\n")
    time.sleep(espera)

    # Validación después de expirar (ahora usando la clave correcta)
    validar_jwt(token, SECRET_OK, "4) Validación DESPUÉS de expirar el JWT (con clave correcta)")

    print("\nFin de la demostración ✔")


if __name__ == "__main__":
    main()
