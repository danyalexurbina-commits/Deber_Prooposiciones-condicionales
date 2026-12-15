
# ==========================================================
# EJERCICIOS DE TABLAS DE VERDAD PARA 3 VARIABLES
# ==========================================================

from tablas_verdad import tabla_verdad


# EJERCICIO 1
# Ley distributiva de la conjuncion sobre la disyuncion
# Resultado esperado: TAUTOLOGIA

print("\nEJERCICIO 1: LEY DISTRIBUTIVA")

tabla_verdad(
    "bic(p and (q or r), (p and q) or (p and r))"
)


# EJERCICIO 2
# Silogismo hipotetico
# Resultado esperado: TAUTOLOGIA

print("\nEJERCICIO 2: SILOGISMO HIPOTETICO")

tabla_verdad(
    "imp(imp(p, q) and imp(q, r), imp(p, r))"
)


# EJERCICIO 3
# Ley de exportacion
# Resultado esperado: TAUTOLOGIA

print("\nEJERCICIO 3: LEY DE EXPORTACION")

tabla_verdad(
    "bic(imp(p and q, r), imp(p, imp(q, r)))"
)


# EJERCICIO 4
# No asociatividad del condicional
# Resultado esperado: CONTINGENCIA

print("\nEJERCICIO 4: NO ASOCIATIVIDAD DEL CONDICIONAL")

tabla_verdad(
    "bic(imp(imp(p, q), r), imp(p, imp(q, r)))"
)


# EJERCICIO 5
# Ley de De Morgan generalizada
# Resultado esperado: TAUTOLOGIA

print("\nEJERCICIO 5: LEY DE DE MORGAN")

tabla_verdad(
    "bic(not(p and q and r), (not p) or (not q) or (not r))"
)


# EJERCICIO 6
# Contradiccion con tres variables
# Resultado esperado: CONTRADICCION

print("\nEJERCICIO 6: CONTRADICCION")

tabla_verdad(
    "(p and q and r) and ((not p) or (not q) or (not r))"
)
