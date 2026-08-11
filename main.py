from character_class import Character
from graph_class import Graph
import sys


def print_menu():
    print("\n" + "=" * 50)
    print("    A SONG OF ICE AND FIRE - GRAPH EXPLORER    ")
    print("=" * 50)
    print("1. Search character by name")
    print("2. List all houses")
    print("3. Filter characters by house")
    print("4. List all groups")
    print("5. Filter characters by group")
    print("6. Find shortest path between two characters (BFS)")
    print("7. Exit")
    print("=" * 50)

def handle_search_by_name(graph:Graph):
    query = input("\nEnter character name to search: ").strip()
    results = graph.search_characters_by_name(query)

    if not results:
        print(f"No characters found matching '{query}'.")
        return

    print(f"\n--- Found {len(results)} character(s) matching '{query}' ---")
    for char in results:
        house_info = f" [{char.house}]" if char.house else "No House"
        print(f" - {char.name} {house_info} (ID: {char.id})")

def handle_filter_by_house(graph:Graph):
    house_query = input("\nEnter house name (e.g. Stark, Lannister): ").strip()
    results = graph.get_characters_by_house(house_query)

    if not results:
        print(f"No characters found for house '{house_query}'.")
        return

    print(f"\n--- Members of House '{house_query}' ({len(results)}) ---")
    for char in results:
        print(f" - {char.name} (ID: {char.id})")

def handle_list_houses(graph:Graph):
    houses = graph.get_all_houses()
    if not houses:
        print("No houses found in the graph.")
        return

    print(f"\n--- Total Houses Registered ({len(houses)}) ---")
    for house in houses:
        print(f" - {house}")

def handle_shortest_path(graph:Graph):
    print("\n--- Find Shortest Path Between Two Characters ---")
    print("Please use character IDs for search (e.g., 'jon_snow', 'tyrion_lannister').")

    start_id = input("Enter the ID of the starting character: ").strip().lower()
    target_id = input("Enter the ID of the target character: ").strip().lower()

    char_start = graph.get_character(start_id)
    char_target = graph.get_character(target_id)

    if not char_start:
        print(f"Character with ID '{start_id}' not found.")
        return
    if not char_target:
        print(f"Character with ID '{target_id}' not found.")
        return

    path = graph.find_shortest_path_undirected(start_id, target_id)

    if path is None:
        print(f"No path found between '{char_start.name}' and '{char_target.name}'.")
    elif len(path) == 0:
        print(f"\nBoth IDs belong to the same character: {char_start.name}.")
    else:
        print(f"\n--- Shortest Path: {char_start.name} -> {char_target.name} ({len(path)} steps) ---")
        for step_idx, (origin_id, rel_type, dest_id, is_inverse) in enumerate(path, 1):
            char_from = graph.get_character(origin_id)
            char_to = graph.get_character(dest_id)

            name_from = char_from.name if char_from else origin_id
            name_to = char_to.name if char_to else dest_id

            if is_inverse:
                print(f"Step {step_idx}: {name_from} <--[{rel_type}]-- {name_to}")
            else:
                print(f"Step {step_idx}: {name_from} --[{rel_type}]--> {name_to}")

def handle_filter_by_group(graph:Graph):
    group_query = input("\nEnter group name (e.g. kingsguard, nights_watch): ").strip()
    results = graph.get_characters_by_group(group_query)

    if not results:
        print(f"No characters found for group '{group_query}'.")
        return

    print(f"\n--- Members of Group '{group_query}' ({len(results)}) ---")
    for char in results:
        print(f" - {char.name} (ID: {char.id})")

def handle_list_groups(graph:Graph):
    groups = graph.get_all_groups()
    if not groups:
        print("No groups found in the graph.")
        return

    print(f"\n--- Total Groups Registered ({len(groups)}) ---")
    for group in groups:
        print(f" - {group}")


def main():
    red = Graph()
    
    try:
        red.load_from_json("characters.json")
        print(f"Loaded {len(red)} characters successfully.")
    except FileNotFoundError:
        print("Error: 'characters.json' file not found. Please ensure the file exists in the current directory.")
        sys.exit(1)

    while True:
        print_menu()
        choice = input("Select an option (1-7): ").strip()

        if choice == '1':
            handle_search_by_name(red)
        elif choice == '2':
            handle_list_houses(red)
        elif choice == '3':
            handle_filter_by_house(red)
        elif choice == '4':
            handle_list_groups(red)
        elif choice == '5':
            handle_filter_by_group(red)
        elif choice == '6':
            handle_shortest_path(red)
        elif choice == '7':
            print("\nValar Morghulis. Exiting application...")
            break
        else:
            print("Invalid option. Please select a number between 1 and 7.")

if __name__ == "__main__":
    main()