from character_class import Character
from graph_class import Graph

if __name__ == "__main__":
    red = Graph()
    red.load_from_json("characters.json")

    start = "jon_snow"
    target = "aerys_ii_targaryen"

    path = red.find_shortest_path_undirected(start, target)

    if path is not None:
        start_name = red.get_character(start).name
        target_name = red.get_character(target).name
        print(f"\n--- Ruta más corta (No Dirigida) entre {start_name} y {target_name} ({len(path)} pasos) ---")

        for step_idx, (origin_id, rel_type, dest_id, is_inverse) in enumerate(path, 1):
            char_from = red.get_character(origin_id)
            char_to = red.get_character(dest_id)
            
            name_from = char_from.name if char_from else origin_id
            name_to = char_to.name if char_to else dest_id

            if is_inverse:
                print(f"Paso {step_idx}: {name_from} <--[{rel_type}]-- {name_to}")
            else:
                print(f"Paso {step_idx}: {name_from} --[{rel_type}]--> {name_to}")
    else:
        print(f"\nNo existe una ruta entre {start} y {target}.")