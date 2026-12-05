from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

if TYPE_CHECKING:
    from .world import BlueDragonWorld


def set_all_rules(world: BlueDragonWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: BlueDragonWorld) -> None:
    pass


def set_all_location_rules(world: BlueDragonWorld) -> None:
    pass

def set_completion_condition(world: BlueDragonWorld) -> None:
    world.set_completion_rule(Has("Victory"))
