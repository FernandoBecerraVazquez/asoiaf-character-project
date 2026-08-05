import json

class Character:
    def __init__(self, character_id: str, name: str, house: str, father: str = None, mother: str = None, spouse: str = None):
        self.id = character_id
        self.name = name
        self.house = house
        self.father = father
        self.mother = mother
        self.spouse = spouse

        self.relations = []

    def add_relation(self, destine: str, relation_type: str):
        self.relations.append({
            "destine": destine,
            "type": relation_type
        })

    def __repr__(self):
        return f"Character({self.name} - {self.house})"


class Graph:
    def __init__(self):
        self.nodes = {}

    def add_character(self, character: Character):
        if character.id not in self.nodes:
            self.nodes[character.id] = character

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
                    spouse=char_data.get('spouse')
                )
                self.add_character(new_character)

            for relation in data:
                character_origin = self.nodes[relation['id']]
                for rel in relation.get('relations', []):
                    character_origin.add_relation(destine=rel['destine'], relation_type=rel['type'])

    def get_character(self, character_id: str):
        return self.nodes.get(character_id)

    def __len__(self):
        return len(self.nodes)
