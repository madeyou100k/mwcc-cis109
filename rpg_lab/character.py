class Character:
    # Base class for player characters and NPCs.

    def __init__(self, name, strength, dexterity, hit_points, armor_class, level=1):
        # Each character starts with its own inventory and no equipped item.
        self._state = {
            "name": name,
            "strength": strength,
            "dexterity": dexterity,
            "hit_points": hit_points,
            "armor_class": armor_class,
            "inventory": [],
            "equipped_item": None,
            "level": level,
        }

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        # Replace the character's state dictionary.
        self._state = value

    @property
    def name(self):
        return self._state["name"]

    @name.setter
    def name(self, value):
        self._state["name"] = value

    @property
    def hit_points(self):
        return self._state["hit_points"]

    @property
    def armor_class(self):
        return self._state["armor_class"]

    @property
    def inventory(self):
        return self._state["inventory"]

    @property
    def equipped_item(self):
        return self._state["equipped_item"]

    @property
    def level(self):
        return self._state["level"]

    def take_damage(self, hit_points):
        # Keep hit points from dropping below zero.
        self._state["hit_points"] = max(0, self.hit_points - hit_points)

    def pickup_item(self, item):
        self.inventory.append(item)

    def drop_item(self, index):
        item = self.inventory.pop(index)

        # Clear the equipped slot if it holds the exact item we dropped.
        if self.equipped_item is item:
            self._state["equipped_item"] = None

    def equip_item(self, index):
        self._state["equipped_item"] = self.inventory[index]

    def attack(self, target):
        # Unarmed attacks deal 1 damage. An equipped item supplies its own damage.
        if self.equipped_item is None:
            damage = 1
        else:
            damage = self.equipped_item.damage

        target.take_damage(damage)
        return damage