import json

# Cargar la base de conocimiento
def cargar_conocimiento():
    try:
        with open("base_conocimiento.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("reglas", []), data.get("hechos", [])
    except Exception as e:
        print("Error cargando la base de conocimiento:", e)
        return [], []


# parte de unificación 

def unificar(patron, hecho_observado):
    return patron["hecho"] == hecho_observado["hecho"] and patron["valor"] == hecho_observado["valor"]

# Resolución SLD con el encadenamiento hacia atras
# Busca si una enfermedad puede deducirse a partir de los hechos por eso es hacia atras

def resolver(query):
    reglas, hechos_observados = cargar_conocimiento()
    print(f"\nConsultando enfermedad: {query}\n")

    for regla in reglas:
        if regla["nombre"] == query:
            print(f"Aplicando regla de {regla['nombre']}")
            pasos = []
            exito = True

            # El ejemplo recursivo que se pidio en clase
            # Ejemplo recursivo:
            # def verificar_sintomas(lista, hechos):
            #     if not lista:
            #         return True
            #     actual = lista[0]
            #     if any(unificar(actual, h) for h in hechos):
            #         return verificar_sintomas(lista[1:], hechos)
            #     else:
            #         return False
            #
            # Y luego llamar: verificar_sintomas(regla["si"], hechos_observados)

            for cond in regla["si"]:
                match = False
                for obs in hechos_observados:
                    if unificar(cond, obs):
                        match = True
                        pasos.append(f" Síntoma confirmado: {cond['hecho']} = {cond['valor']}")
                        break
                if not match:
                    pasos.append(f" Falta síntoma: {cond['hecho']} = {cond['valor']}")
                    exito = False
                    break

            for paso in pasos:
                print(paso)

            return exito
    # recordar que en esta base de conocimiento solo se pusieron dos enfermedades, no la bc completa
    print("Enfermedad no encontrada en la base de conocimiento.")
    return False

# Ejecución principal

if __name__ == "__main__":
    # Las consultas a resolver
    consultas = [
        "Botrytis cinerea (Moho gris)",
        "Phytophthora cactorum (Pudrición de la corona)"
    ]

    for consulta in consultas:
        resultado = resolver(consulta)
        if resultado:
            print(f"\nDiagnóstico: la planta presenta {consulta}\n")
        else:
            print(f"\nDiagnóstico: no se cumplen todos los síntomas para {consulta}\n")
