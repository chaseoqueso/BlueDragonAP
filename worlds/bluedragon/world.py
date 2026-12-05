from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as bluedragon_options  # rename due to a name conflict with World.options

class BlueDragonWorld(World):
    """
    Blue Dragon is a JRPG developed in 2007 by Mistwalker and Artoon in collaboration with Microsoft Game Studios Japan and published by Microsoft Game Studios for the Xbox 360. 
    The story follows Shu and his friends as they as they travel across the world, learning to use shadow magic to prevent the ancient mage Nene from establishing a new world order.
    """

    game = "Blue Dragon"

    web = web_world.BlueDragonWebWorld()

    options_dataclass = bluedragon_options.BlueDragonOptions
    options: bluedragon_options.BlueDragonOptions 

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Talta Village"

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)


    def create_item(self, name: str) -> items.BlueDragonItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return {}
