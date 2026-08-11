import json
from collections import deque
from character_class import Character

class Graph:
    def __init__(self):
        self.nodes = {}
        self.adjacency = {}

    def add_character(self, character: Character):
        if character.id not in self.nodes:
            self.nodes[character.id] = character
            self.adjacency[character.id] = []

    def load_from_json(self, json_file: str):
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

            for char_data in data:
                new_character = Character(
                    character_id=char_data['id'],
                    name=char_data['name'],
                    house=char_data['house'],
                    father=char_data.get('father'),
                    mother=char_data.get('mother'),
                    spouse=char_data.get('spouse'),
                    group=char_data.get('group')
                )
                self.add_character(new_character)

            for relation in data:
                origin_id = relation['id']
                character_origin = self.nodes[origin_id]

                for rel in relation.get('relations', []):
                    destine_id = rel['destine'] 
                    rel_type = rel['type']

                    character_origin.add_relation(destine_id=destine_id, relation_type=rel_type)

                    self.adjacency[origin_id].append((destine_id, rel_type, False))  # False indicates the edge is directed

                    if destine_id not in self.adjacency:
                        self.adjacency[destine_id] = []

                    self.adjacency[destine_id].append((origin_id, rel_type, True))  # True indicates the edge is directed

    def find_shortest_path_undirected(self, start_id: str, target_id: str):
        if start_id not in self.nodes or target_id not in self.nodes:
            return None

        if start_id == target_id:
            return []

        visited = {start_id}
        queue = deque([(start_id, [])])

        while queue:
            current_id, path = queue.popleft()

            if current_id == target_id:
                return path

            for neighbor_id, rel_type, is_inverse in self.adjacency.get(current_id, []):
                if neighbor_id not in visited:
                    visited.add(neighbor_id)
                    step = (current_id, rel_type, neighbor_id, is_inverse)
                    queue.append((neighbor_id, path + [step]))

        return None

    def get_character(self, character_id: str):
        return self.nodes.get(character_id)

    def __len__(self):
        return len(self.nodes)

    def get_characters_by_house(self, house_name: str):
        house_clean = house_name.strip().lower()
        matching_characters = [
            char for char in self.nodes.values()
            if char.house and house_clean in char.house.strip().lower()
        ]

        return matching_characters if matching_characters else None

    def search_characters_by_name(self, query: str):
        query_clean = query.strip().lower()
        if not query_clean:
            return []

        matching_characters = [
            char for char in self.nodes.values()
            if query_clean in char.name.strip().lower()
        ]
        return matching_characters if matching_characters else None

    def get_all_houses(self):
        houses = {char.house for char in self.nodes.values() if char.house is not None}

        return sorted(list(houses))

    def get_characters_by_group(self, group_name: str):
        group_clean = group_name.strip().lower()
        matching_characters = [
            char for char in self.nodes.values()
            if char.group and group_clean in char.group.strip().lower()
        ]

        return matching_characters if matching_characters else None

    def get_all_groups(self):
        groups = {char.group for char in self.nodes.values() if char.group is not None}

        return sorted(list(groups))
