
class Character:
    def __init__(self, character_id: str, name: str, house: str, father: str = None, mother: str = None, spouse: str = None, group: str = None):
        self.id = character_id
        self.name = name
        self.house = house
        self.father = father
        self.mother = mother
        self.spouse = spouse
        self.group = group


        self.relations = []

    def add_relation(self, destine_id: str, relation_type: str):
        self.relations.append({
            "destine": destine_id,
            "type": relation_type
        })

    def __repr__(self):
        return f"Character({self.name} - {self.house})"



        
