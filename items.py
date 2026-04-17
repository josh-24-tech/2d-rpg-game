# Item and Inventory System

from config import *

class Item:
    def __init__(self, name, item_type, rarity=RARITY_COMMON, description=""):
        self.name = name
        self.item_type = item_type  # 'weapon', 'armor', 'accessory', 'potion', 'food', 'rare'
        self.rarity = rarity
        self.description = description
    
    def __repr__(self):
        return f"{self.name} ({self.rarity})"

class Weapon(Item):
    def __init__(self, name, atk_bonus, rarity=RARITY_COMMON, description=""):
        super().__init__(name, "weapon", rarity, description)
        self.atk_bonus = atk_bonus
    
    def to_dict(self):
        return {
            'name': self.name,
            'type': self.item_type,
            'atk_bonus': self.atk_bonus,
            'rarity': self.rarity,
            'description': self.description
        }

class Armor(Item):
    def __init__(self, name, def_bonus, hp_bonus=0, rarity=RARITY_COMMON, description=""):
        super().__init__(name, "armor", rarity, description)
        self.def_bonus = def_bonus
        self.hp_bonus = hp_bonus
    
    def to_dict(self):
        return {
            'name': self.name,
            'type': self.item_type,
            'def_bonus': self.def_bonus,
            'hp_bonus': self.hp_bonus,
            'rarity': self.rarity,
            'description': self.description
        }

class Accessory(Item):
    def __init__(self, name, stat_bonus, rarity=RARITY_COMMON, description=""):
        super().__init__(name, "accessory", rarity, description)
        self.stat_bonus = stat_bonus  # Dict of stat: bonus
    
    def to_dict(self):
        return {
            'name': self.name,
            'type': self.item_type,
            'stat_bonus': self.stat_bonus,
            'rarity': self.rarity,
            'description': self.description
        }

class Consumable(Item):
    def __init__(self, name, effect, rarity=RARITY_COMMON, description=""):
        super().__init__(name, "consumable", rarity, description)
        self.effect = effect  # Dict of what it does
    
    def to_dict(self):
        return {
            'name': self.name,
            'type': self.item_type,
            'effect': self.effect,
            'rarity': self.rarity,
            'description': self.description
        }

# Weapons
WEAPONS = {
    'iron_sword': Weapon(
        name="Iron Sword",
        atk_bonus=5,
        rarity=RARITY_COMMON,
        description="Basic iron weapon"
    ),
    'steel_sword': Weapon(
        name="Steel Sword",
        atk_bonus=12,
        rarity=RARITY_UNCOMMON,
        description="Reliable steel blade"
    ),
    'flame_sword': Weapon(
        name="Flame Sword",
        atk_bonus=18,
        rarity=RARITY_RARE,
        description="Sword infused with fire"
    ),
    'legendary_blade': Weapon(
        name="Legendary Blade",
        atk_bonus=30,
        rarity=RARITY_LEGENDARY,
        description="The ultimate weapon"
    ),
}

# Armor
ARMOR = {
    'leather_armor': Armor(
        name="Leather Armor",
        def_bonus=3,
        hp_bonus=10,
        rarity=RARITY_COMMON,
        description="Light protection"
    ),
    'iron_armor': Armor(
        name="Iron Armor",
        def_bonus=8,
        hp_bonus=20,
        rarity=RARITY_UNCOMMON,
        description="Solid iron protection"
    ),
    'dragon_scale': Armor(
        name="Dragon Scale Armor",
        def_bonus=15,
        hp_bonus=50,
        rarity=RARITY_RARE,
        description="Armor from a dragon"
    ),
    'ancient_guardian': Armor(
        name="Ancient Guardian Armor",
        def_bonus=25,
        hp_bonus=80,
        rarity=RARITY_LEGENDARY,
        description="Legendary protective armor"
    ),
}

# Accessories
ACCESSORIES = {
    'health_ring': Accessory(
        name="Health Ring",
        stat_bonus={'max_hp': 15},
        rarity=RARITY_COMMON,
        description="Increases maximum HP"
    ),
    'mana_amulet': Accessory(
        name="Mana Amulet",
        stat_bonus={'max_mp': 15},
        rarity=RARITY_UNCOMMON,
        description="Increases maximum MP"
    ),
    'agility_boots': Accessory(
        name="Agility Boots",
        stat_bonus={'agi': 5},
        rarity=RARITY_UNCOMMON,
        description="Increases speed"
    ),
    'luck_charm': Accessory(
        name="Luck Charm",
        stat_bonus={'luck': 10},
        rarity=RARITY_RARE,
        description="Increases critical chance"
    ),
}

# Consumables
CONSUMABLES = {
    'health_potion': Consumable(
        name="Health Potion",
        effect={'heal_hp': 50},
        rarity=RARITY_COMMON,
        description="Restore 50 HP"
    ),
    'mana_potion': Consumable(
        name="Mana Potion",
        effect={'heal_mp': 30},
        rarity=RARITY_COMMON,
        description="Restore 30 MP"
    ),
    'mega_potion': Consumable(
        name="Mega Potion",
        effect={'heal_hp': 150},
        rarity=RARITY_UNCOMMON,
        description="Restore 150 HP"
    ),
    'elixir': Consumable(
        name="Elixir",
        effect={'heal_hp': 200, 'heal_mp': 100},
        rarity=RARITY_RARE,
        description="Restore all HP and MP"
    ),
    'stat_boost': Consumable(
        name="Stat Boost Food",
        effect={'atk_boost': 10, 'duration': 5},
        rarity=RARITY_UNCOMMON,
        description="Temporary ATK increase"
    ),
}

class Inventory:
    def __init__(self):
        self.items = []
        self.max_slots = 20
        
    def add_item(self, item):
        """Add item to inventory"""
        if len(self.items) < self.max_slots:
            self.items.append(item)
            return True
        return False
    
    def remove_item(self, item):
        """Remove item from inventory"""
        if item in self.items:
            self.items.remove(item)
            return True
        return False
    
    def use_item(self, item):
        """Use a consumable item"""
        if item in self.items:
            self.remove_item(item)
            return item.effect
        return None
    
    def get_items_by_type(self, item_type):
        """Get all items of a certain type"""
        return [item for item in self.items if item.item_type == item_type]
    
    def is_full(self):
        """Check if inventory is full"""
        return len(self.items) >= self.max_slots
    
    def get_item_count(self):
        """Get number of items in inventory"""
        return len(self.items)
    
    def clear(self):
        """Clear inventory"""
        self.items = []

def get_item(item_name, item_type='weapon'):
    """Get an item by name"""
    if item_type == 'weapon':
        return WEAPONS.get(item_name)
    elif item_type == 'armor':
        return ARMOR.get(item_name)
    elif item_type == 'accessory':
        return ACCESSORIES.get(item_name)
    elif item_type == 'consumable':
        return CONSUMABLES.get(item_name)
    return None
