from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle

class Chestsanity(DefaultOnToggle):
    """
    Adds each individual chest as a location.
    The item that would normally be in each chest is added to the item pool.
    """

    display_name = "Chestsanity"

@dataclass
class BlueDragonOptions(PerGameCommonOptions):
    chestsanity: Chestsanity

option_groups = [
    OptionGroup(
        "Gameplay Options",
        [Chestsanity],
    ),
]

option_presets = {
    "default": {
        "chestsanity": True,
    },
}
