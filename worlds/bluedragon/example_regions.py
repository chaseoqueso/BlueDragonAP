from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import BlueDragonWorld

# A region is a container for locations ("checks"), which connects to other regions via "Entrance" objects.
# Many games will model their Regions after physical in-game places, but you can also have more abstract regions.
# For a location to be in logic, its containing region must be reachable.
# The Entrances connecting regions can have rules - more on that in rules.py.
# This makes regions especially useful for traversal logic ("Can the player reach this part of the map?")

# Every location must be inside a region, and you must have at least one region.
# This is why we create regions first, and then later we create the locations (in locations.py).


def create_and_connect_regions(world: BlueDragonWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: BlueDragonWorld) -> None:
    talta_village = Region("Talta Village", world.player, world.multiworld)
    ancient_ruins_caverns = Region("Ancient Ruins - Caverns", world.player, world.multiworld)
    flying_fortress = Region("Flying Fortress", world.player, world.multiworld)

    regions = [
        talta_village,
        ancient_ruins_caverns,
        flying_fortress
    ]

    world.multiworld.regions += regions


def connect_regions(world: BlueDragonWorld) -> None:
    talta_village = world.get_region("Talta Village")
    ancient_ruins_caverns = world.get_region("Ancient Ruins - Caverns")
    flying_fortress = world.get_region("Flying Fortress")

    talta_village.connect(ancient_ruins_caverns, "Talta Village to Ancient Ruins - Caverns")
    ancient_ruins_caverns.connect(flying_fortress, "Ancient Ruins - Caverns to Flying Fortress")
