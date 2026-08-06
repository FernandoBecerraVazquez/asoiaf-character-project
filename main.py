from character_class import Character
from graph_class import Graph

if __name__ == "__main__":
    red = Graph()
    red.load_from_json("characters.json")

    # 1. Obtener todas las Casas disponibles
    all_houses = red.get_all_houses()
    print("Houses on the graph:", ", ".join(all_houses))

    # 2. Filtrar personajes por Casa
    target_house = "Stark"
    starks = red.get_characters_by_house(target_house)
    print(f"\n--- Members of House {target_house} ({len(starks)}) ---")
    for char in starks:
        print(f" - {char.name} (ID: {char.id})")

    # 3. Buscar personajes por coincidencia en el nombre
    search_term = "tyr"
    results = red.search_characters_by_name(search_term)
    print(f"\n--- Search results for '{search_term}' ({len(results)}) ---")
    for char in results:
        print(f" - {char.name} ({char.house}) [ID: {char.id}]")