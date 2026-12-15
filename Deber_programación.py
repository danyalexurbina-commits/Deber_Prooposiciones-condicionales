
# ==========================================================
# GENERADOR DE TABLAS DE VERDAD PARA 3 VARIABLES (p, q, r)
# Adaptado del codigo de Alejandro Aldas-Alarcon - EPN 2026
# ==========================================================

# PASO 1: DEFINICION DE CONECTIVOS LOGICOS

def imp(a, b):
    return (not a) or b


def bic(a, b):
    return a == b


# PASO 2: CONFIGURACION DE LOS VALORES DE VERDAD

simbolo = {True: "V", False: "F"}
valores = [True, False]


# PASO 3: GENERACION DE LA TABLA DE VERDAD

def tabla_verdad(expresion):

    resultados = []

    ancho_expr = max(len(expresion) + 2, 15)
    ancho_total = 28 + ancho_expr

    print("\n" + "=" * ancho_total)
    print(f"| {'p':^5} | {'q':^5} | {'r':^5} | "
          f"{expresion:^{ancho_expr}} |")
    print("=" * ancho_total)

    try:

        for p in valores:
            for q in valores:
                for r in valores:

                    resultado = bool(eval(
                        expresion,
                        {"__builtins__": {}},
                        {"p": p, "q": q, "r": r,
                         "imp": imp, "bic": bic}
                    ))

                    resultados.append(resultado)

                    print(
                        f"| {simbolo[p]:^5} | "
                        f"{simbolo[q]:^5} | "
                        f"{simbolo[r]:^5} | "
                        f"{simbolo[resultado]:^{ancho_expr}} |"
                    )

        print("=" * ancho_total)

        # PASO 4: CLASIFICACION DE LA PROPOSICION

        if all(resultados):
            print("Clasificacion: TAUTOLOGIA")

        elif not any(resultados):
            print("Clasificacion: CONTRADICCION")

        else:
            print("Clasificacion: CONTINGENCIA")

    except Exception as error:

        print("Error en la expresion logica.")
        print("Detalle:", error)


# PASO 5: EJECUCION DEL PROGRAMA PRINCIPAL

if __name__ == "__main__":

    print("=== GENERADOR DE TABLAS DE VERDAD ===")
    print("Variables disponibles: p, q, r")
    print("Operadores permitidos:")
    print("Conjuncion    : p and q")
    print("Disyuncion    : p or q")
    print("Negacion      : not p")
    print("Condicional   : imp(p, q)")
    print("Bicondicional : bic(p, q)")
    print("-" * 55)

    expresion = input("Ingresa la expresion logica: ")

    tabla_verdad(expresion)
