import random

from character import Character
from weapons import Shortsword

class PlayerCharacter(Character):
    # A playable character that gains levels after surviving encounters.

    def __init__(self, name="Player"):
        # Roll the player's starting stats. Character defaults to level 1.
        super().__init__(
            name=name,
            strength=random.randint(1, 20),
            dexterity=random.randint(1, 20),
            hit_points=random.randint(1, 8),
            armor_class=10,
        )

        # Add a Shortsword and equip it from the first inventory slot.
        self.pickup_item(Shortsword())
        self.equip_item(0)

    def level_up(self):
        # The professor's Encounter calls this after the player survives.
        self.state["level"] += 1