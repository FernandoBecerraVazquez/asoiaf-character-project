from classes import Character, Graph

if __name__ == "__main__":
    red = Graph()
    red.load_from_json("characters.json")

    print(f"Total de personajes cargados en el grafo: {len(red)}")

    # Probar la lectura de un personaje
    jon = red.get_character("jon_snow")
    if jon:
        print(f"\n--- {jon.name} ({jon.house}) ---")
        print("Recorded Relations:")
        for r in jon.relations:
            print(f"  -> Is '{r['type']}' of '{r['destine']}'")