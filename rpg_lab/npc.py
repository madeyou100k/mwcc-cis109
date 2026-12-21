import random

from character import Character
from weapons import Scimitar

class NPC(Character):
    # Base class for non-player characters.

    def __init__(self, name="NPC"):
        # Roll the starting stats and pass them to Character.
        super().__init__(
            name=name,
            strength=random.randint(1, 20),
            dexterity=random.randint(1, 20),
            hit_points=random.randint(1, 8),
            armor_class=10,
        )

class Goblin(NPC):
    # An NPC equipped with a Scimitar.

    def __init__(self, name="Monster"):
        # NPC handles rolling stats and setting up the inventory.
        super().__init__(name=name)

        # Add the Scimitar to the first inventory slot and equip it.
        self.pickup_item(Scimitar())
        self.equip_item(0)