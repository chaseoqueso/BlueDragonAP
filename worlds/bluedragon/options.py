from dataclasses import dataclass
from enum import Enum
import sys

sys.path.append('../..')
from Options import Choice, OptionGroup, OptionSet, PerGameCommonOptions, Range, Toggle, DefaultOnToggle

class SanityType(Enum):
    CHEST = 0
    SHOP = 1
    WARP = 2
    SKILL = 3
    HARD_CHEST = 4

class Goal(Choice):
    """
    Determines the condition the player must reach to win.

    - **Disc 1:** The goal is to shoot down Nene's mechat after completing the Flying Fortress
    - **Disc 2:** The goal is to escape Nene's Fortress 
    - **Disc 3:** The goal is to defeat the final boss in the Primitive Cube
    - **Superbosses:** The goal is to defeat King Poo, Golden Mecha Robo, and the five dragons
    """

    display_name = "Goal Condition"
    option_disc1 = 0
    option_disc2 = 1
    option_disc3 = 2
    option_superbosses = 3
    default = 0

class ProgressiveSkills(DefaultOnToggle):
    """
    If Skillsanity is anything other than disabled, will make skills which are normally progressive in-game (such as Black Magic, Magic Sword, the two Counterattack skills, etc.) into progressive AP items.
    """
    display_name = "Progressive Skills"

class Chestsanity(DefaultOnToggle):
    """
    Adds each individual chest as a location.
    The item that would normally be in each chest is added to the item pool.
    """

    display_name = "Chestsanity"

class Shopsanity(OptionSet):
    """
    Randomizes the items that will be available for purchase in the different shop types.

    - **Items:** Randomizes the items available in the Item Shops that normally carry consumable items.
    - **Spells:** Randomizes the items available in Spell Shops.
    - **Accessories:** Randomizes the items available in Accessory Shops.
    - **Toripo:** Randomizes the items available in Toripo's medal shop. Items in this shop will not be able to be purchased repeatedly.
    """

    display_name = "Warpsanity"
    valid_keys = [
        "Items",
        "Spells",
        "Accessories",
        "Toripo"
    ]
    default = [
        "Items",
        "Spells",
        "Accessories"
    ]

class Warpsanity(Choice):
    """
    Determines how Warp Keys and Warp Points are randomized

    - **Disabled:** Warp Keys and Warp Points will not be randomized.
    - **Randomize Warp Points:** Warp Keys are received from the winking patroller boss as normal. Activating a Warp Device sends a check. Each Warp Point cannot be used until its corresponding Warp Point Unlock item is received.
    - **Randomize Warp Keys:** Only the Warp Keys are randomized. The 23 Warp Keys are added to the item pool, and defeating the winking patroller boss in the drill machine sends 23 checks at once. Warp Points are unlocked by activating Warp Devices, as normal.
    - **Randomize Warp Points and Keys:** Defeating the winking patroller boss in the drill machine enables the ability to activate Warp Devices, but the Warp Key items are added to the item pool. Activating a Warp Device sends a check in addition to unlocking the Warp Point.
    """

    display_name = "Warpsanity"
    option_disabled = 0
    option_warp_points = 1
    option_warp_keys = 2
    option_warp_points_and_keys = 3
    default = 3

class Skillsanity(Choice):
    """
    Randomizes how Skills are received and how ranking up sends checks.

    - **Disabled:** Skills are received by ranking up, as normal.
    - **No Requirements Global:** Skills are randomized into the item pool. The first time any character reaches a rank that would unlock a certain skill, a check is sent. Receiving a skill item unlocks that skill for all characters.
    - **Requires Rank Global:** Skills are randomized into the item pool. The first time any character reaches a rank that would unlock a certain skill, a check is sent. Receiving a skill item unlocks that skill for all characters, but can only be equipped if they are high enough rank to earn the skill normally.
    - **No Requirements Per Character:** Each character's skills are randomized into the item pool. Each time each character reaches a rank that would unlock a certain skill, a check is sent. Receiving a skill item for a character unlocks that skill for that character.
    - **Requires Rank Per Character:** Each character's skills are randomized into the item pool. Each time each character reaches a rank that would unlock a certain skill, a check is sent. Receiving a skill item for a character unlocks that skill for that character, but can only be equipped if they are high enough rank to earn the skill normally.
    """

    display_name = "Skillsanity"
    option_disabled = 0
    option_no_requirements_global = 1
    option_requires_rank_global = 2
    option_no_requirements_per_character = 3
    option_requires_rank_per_character = 4
    default = 2

class HardChests(OptionSet):
    """
    Whether to randomize each of the hard-to-access chests
    """
    display_name = "Randomize Hard-to-Reach Chests"
    valid_keys = [
        "Dragon Bracelet",
        "King Poo Rewards",
        "Golden Mecha Robo Rewards"
    ]
    default = []


@dataclass
class BlueDragonOptions(PerGameCommonOptions):
    goal: Goal
    progressive_skills: ProgressiveSkills
    chestsanity: Chestsanity
    shopsanity: Shopsanity
    warpsanity: Warpsanity
    skillsanity: Skillsanity
    hard_chests: HardChests

option_groups = [
    OptionGroup(
        "Goal Options",
        [Goal, ProgressiveSkills]
    ),
    OptionGroup(
        "Randomization Options",
        [Chestsanity, Shopsanity, Warpsanity, Skillsanity, HardChests]
    ),
]

option_presets = {
    "default": {
        "goal": 0,
        "progressive_skills": True,
        "chestsanity": True,
        "shopsanity": ["Items", "Spells", "Accessories"],
        "warpsanity": 3,
        "skillsanity": 2,
        "hard_chests": [],
    },
}
