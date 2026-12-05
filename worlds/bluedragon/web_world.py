from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

from .options import option_groups, option_presets

class BlueDragonWebWorld(WebWorld):
    game = "Blue Dragon"
    theme = "grassFlowers"

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Blue Dragon for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["chaseoqueso"],
    )

    tutorials = [setup_en]

    option_groups = option_groups
    options_presets = option_presets
