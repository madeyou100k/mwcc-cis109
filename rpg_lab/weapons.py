from item import Item

# Scimitar inherits from the Item superclass
class Scimitar(Item):

    def __init__(self):

        # Initialize the Scimitar's attributes
        super().__init__("Scimitar", 1, 6, 2)


# Shortsword inherits from the Item superclass
class Shortsword(Item):

    def __init__(self):

        # Initialize the Shortsword's attributes
        super().__init__("Shortsword", 1, 6)