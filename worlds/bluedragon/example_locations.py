from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import example_items

if TYPE_CHECKING:
    from .world import BlueDragonWorld

LOCATION_NAME_TO_ID = {
    "Talta Village: Coluti Dialogue": 1,
    "Ancient Ruins - Caverns: Stone Bracelet Chest" : 2,
    "Ancient Ruins - Caverns: Phoenix Talon Chest" : 3,
}

class BlueDragonLocation(Location):
    game = "Blue Dragon"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: BlueDragonWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: BlueDragonWorld) -> None:
    talta_village = world.get_region("Talta Village")
    talta_village_locations = get_location_names_with_ids([
        "Talta Village: Coluti Dialogue",
    ])
    talta_village.add_locations(talta_village_locations, BlueDragonLocation)

    ancient_ruins_caverns = world.get_region("Ancient Ruins - Caverns")
    ancient_ruins_caverns_locations = get_location_names_with_ids([
        "Ancient Ruins - Caverns: Stone Bracelet Chest",
        "Ancient Ruins - Caverns: Phoenix Talon Chest",
    ])
    ancient_ruins_caverns.add_locations(ancient_ruins_caverns_locations, BlueDragonLocation)

   


def create_events(world: BlueDragonWorld) -> None:
    # final_boss_room.add_event(
    #     "Final Boss Defeated", "Victory", location_type=BlueDragonLocation, item_type=items.BlueDragonItem
    # )
    pass
