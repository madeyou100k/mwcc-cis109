import random

# Base class for inventory items
class Item:

    def __init__(self, name, min_damage=0, max_damage=0,
                 damage_modifier=0):

        # Initialize item attributes
        self.name = name
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.damage_modifier = damage_modifier

    # Calculate the item's damage value
    @property
    def damage(self):
        return random.randint(
            self.min_damage, self.max_damage
        ) + self.damage_modifier

    # Return a readable description of the item
    def __str__(self):
        return self.name