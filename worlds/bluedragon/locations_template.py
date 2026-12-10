from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import BlueDragonWorld

LOCATION_NAME_TO_ID = {
}

class BlueDragonLocation(Location):
    game = "Blue Dragon"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: BlueDragonWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: BlueDragonWorld) -> None:
    
    if world.options.chestsanity:
        pass
    
def create_events(world: BlueDragonWorld) -> None:
    primitive_cube_cauldron_chamber = world.get_region("Primitive Cube - Cauldron Chamber")
    primitive_cube_cauldron_chamber.add_event("Destroy Defeated", "Victory", location_type=BlueDragonLocation, item_type=items.BlueDragonItem)