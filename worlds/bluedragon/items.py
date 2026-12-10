from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import BlueDragonWorld

ITEM_NAME_TO_ID = {
    "HP Up Elixir" : 1,
    "Mega Medicine" : 2,
    "Ancient Warrior's Bracelet" : 3,
    "Magical Medicine" : 4,
    "The Way of the Thief" : 5,
    "Sapphire" : 6,
    "Sleep Powder" : 7,
    "Medals x 7" : 8,
    "Ordeal Ring" : 9,
    "Medals" : 10,
    "Medals x 9" : 11,
    "Grand Shadow Crystal" : 12,
    "Ordeal Earring" : 13,
    "Medals x 3" : 14,
    "Flame Bracelet" : 15,
    "Devee Idol" : 16,
    "Ultra Medicine" : 17,
    "Invisibility Elixir" : 18,
    "Grand Ruby" : 19,
    "Mega Magical Medicine" : 20,
    "Medals x 8" : 21,
    "Lv 3 - Winda" : 22,
    "Gold x 2000" : 23,
    "Broken Eternal Engine" : 24,
    "Acorn Shoes" : 25,
    "Eternal Engine Bracelet" : 26,
    "Kimono Sash" : 27,
    "Thorn Branch" : 28,
    "Part of Eternal Engine" : 29,
    "Prismatic Crystal" : 30,
    "Iridescent Wind" : 31,
    "Iridescent Cyclone" : 32,
    "Medicine" : 33,
    "Antidote" : 34,
    "Ruby" : 35,
    "Stone Bracelet" : 36,
    "Lv 3 - Reflect" : 37,
    "Mystery Part Alpha" : 38,
    "Lv 3 - Anchor" : 39,
    "Gorgo Elixir" : 40,
    "Ancient Feather" : 41,
    "Black Belt" : 42,
    "Gravitic Ring" : 43,
    "Eternity Earring" : 44,
    "Lv 4 - Kelolon" : 45,
    "Devee Elixir" : 46,
    "Grand Amethyst" : 47,
    "Magic Elixir" : 48,
    "Grand Light Crystal" : 49,
    "Repeater Weed" : 50,
    "Zephyr Chocolate" : 51,
    "Bow Tie" : 52,
    "Medals x 5" : 53,
    "Medals x 10" : 54,
    "Poo Bracelet" : 55,
    "Cure-All" : 56,
    "Power-Swap Dart" : 57,
    "Lv 6 - Groundus" : 58,
    "Lv 5 - Waterus" : 59,
    "Chain" : 60,
    "Medals x 25" : 61,
    "Grand Tribes' Necklace" : 62,
    "Alacrity Elixir" : 63,
    "Mirror Earring" : 64,
    "Gold x 1000" : 65,
    "Flawless Sapphire" : 66,
    "Scarf" : 67,
    "Gem of Jibral" : 68,
    "MP Boost Elixir" : 69,
    "Generalist Heart" : 70,
    "Mega MP Up Elixir" : 71,
    "Magic Shoes" : 72,
    "Flawless Amethyst" : 73,
    "Lv 6 - Quickus" : 74,
    "Lv 6 - Zephyrus" : 75,
    "Sahlia's Cookie" : 76,
    "Cookie Recipe" : 77,
    "Kelolon Necklace" : 78,
    "Eternal Engine Necklace" : 79,
    "Coating Part B" : 80,
    "Ghost-Crusher Bracelet" : 81,
    "Mega HP Up Elixir" : 82,
    "Ultra Magical Medicine" : 83,
    "Aurora Droplet" : 84,
    "Fortification Elixir" : 85,
    "Medals x 2" : 86,
    "Eyepatch" : 87,
    "Forbidden Crystals" : 88,
    "Shadow Crystal" : 89,
    "Light Crystal" : 90,
    "Missile Upgrade Part B" : 91,
    "Mirror Bracelet" : 92,
    "Special Gift Card" : 93,
    "Fire Ring" : 94,
    "Princess' Kiss" : 95,
    "Deodorant" : 96,
    "Lv 3 - Heala" : 97,
    "Mobility Balm" : 98,
    "Ancient Phonograph" : 99,
    "Thorn Grass" : 100,
    "Kelolon Powder" : 101,
    "Steadiness Salve" : 102,
    "Grand Tribes' Earring" : 103,
    "Grand Tribes' Ring" : 104,
    "Mega Invisibility Elixir" : 105,
    "Medals x 20" : 106,
    "Body Builder's Elixir" : 107,
    "Banana" : 108,
    "First-Aid Urn" : 109,
    "War-Mage Elixir" : 110,
    "Medals x 4" : 111,
    "Vitality Elixir" : 112,
    "Dog Collar" : 113,
    "Royal's Ring" : 114,
    "Thorn Vines" : 115,
    "Stout Garlic" : 116,
    "Leather Belt" : 117,
    "Shield Earring" : 118,
    "Water Earring" : 119,
    "Grand Emerald" : 120,
    "Ancient Fossil" : 121,
    "Lv 4 - Resista" : 122,
    "Gold x 3000" : 123,
    "Grand Sapphire" : 124,
    "Amethyst" : 125,
    "Mental Surge" : 126,
    "Shell Earring" : 127,
    "Shell Badge" : 128,
    "Phoenix Talon" : 129,
    "Barrier Magic Heart" : 130,
    "Gold x 100" : 131,
    "Phoenix Wing" : 132,
    "Magical Fortification Elixir" : 133,
    "Kelolon Elixir" : 134,
    "Fireplace Key" : 135,
    "Gold x 300" : 136,
    "Stone Necklace" : 137,
    "Bellybutton Ring of Fire" : 138,
    "Creature Compendium" : 139,
    "Lv 1 - Flare" : 140,
    "Stone Earring" : 141,
    "Cross Trainers" : 142,
    "Stone Ring" : 143,
    "Emerald" : 144,
    "Fresh Garlic" : 145,
    "Gold x 200" : 146,
    "Copper Bracelet" : 147,
    "Gold x 500" : 148,
    "Copper Earring" : 149,
    "Bellybutton Ring of Water" : 150,
    "No-Ghost Device" : 151,
    "Ancient Warrior's Necklace" : 152,
    "Lv 1 - Shine" : 153,
    "Lv 5 - Slowus" : 154,
    "Lv 6 - Trapfloorus" : 155,
    "Ancient Warrior's Earring" : 156,
    "Head Doctor's Office Key" : 157,
    "Silver Ring" : 158,
    "Silver Bracelet" : 159,
    "Magic Crystal Ring" : 160,
    "Safe Key" : 161,
    "Black Magic Heart" : 162,
    "White Magic Heart" : 163,
    "Silver Necklace" : 164,
    "Magic Crystal Necklace" : 165,
    "Lv 5 - Shellus" : 166,
    "Treasure Chest Key" : 167,
    "Poison Powder" : 168,
    "Silver Earring" : 169,
    "Magic Crystal Bracelet" : 170,
    "Medals x 6" : 171,
    "Hexagonal Crystal" : 172,
    "Lv 3 - Flara" : 173,
    "Water Necklace" : 174,
    "Fish-Shaped Key" : 175,
    "Flip-Flops" : 176,
    "Earth Bracelet" : 177,
    "Death Earring" : 178,
    "Spirit of the Elder Tree" : 179,
    "Water Ring" : 180,
    "Lv 4 - Shina" : 181,
    "Earth Necklace" : 182,
    "Wind Earring" : 183,
    "Earth Ring" : 184,
    "Gabo Leaf" : 185,
    "Wind Bracelet" : 186,
    "Lv 2 - Dizzy" : 187,
    "Lv 2 - Resist" : 188,
    "Lv 5 - Windus" : 189,
    "Medals x 40" : 190,
    "Ordeal Necklace" : 191,
    "Earth Earring" : 192,
    "Spark Dragon's Fang" : 193,
    "Flawless Ruby" : 194,
    "Flawless Emerald" : 195,
    "Lv 4 - Cure Paralysis" : 196,
    "Fire Earring" : 197,
    "Wind Necklace" : 198,
    "Water Bracelet" : 199,
    "Jibral Ring" : 200,
    "Shabby Book" : 201,
    "Jibral Earring" : 202,
    "Lv 4 - Trapfloora" : 203,
    "Lv 4 - Shadowa" : 204,
    "Elevator Key" : 205,
    "Jibral Bracelet" : 206,
    "Supermetal Necklace" : 207,
    "Supermetal Earring" : 208,
    "Shoes of the Ancients" : 209,
    "Bellybutton Ring of Wind" : 210,
    "Stone Shoes" : 211,
    "Ancient Sorcerer's Necklace" : 212,
    "Moody Dragon's Fang" : 213,
    "Crystal Ring" : 214,
    "Renew Earring" : 215,
    "Shoes of Hermes" : 216,
    "Ballet Shoes" : 217,
    "Lv 5 - Shieldus" : 218,
    "Mystery Part Beta" : 219,
    "Golden Eternal Engine" : 220,
    "Medals x 15" : 221,
    "Kerchief" : 222,
    "Crystal Bracelet" : 223,
    "Belt of Hermes" : 224,
    "Ancient Warrior's Ring" : 225,
    "Champion's Belt" : 226,
    "Lv 5 - Flarus" : 227,
    "Mirror Ring" : 228,
    "Lv 5 - Regenera" : 229,
    "Lv 6 - Resistus" : 230,
    "Lv 6 - Cure-All" : 231,
    "Lv 6 - Extractus" : 232,
    "Lv 5 - Erase" : 233,
    "Lv 5 - Healus" : 234,
    "Lv 5 - Reflecta" : 235,
    "Lv 5 - Paralyze" : 236,
    "Lv 5 - HP Max Up" : 237,
    "Mirror Necklace" : 238,
    "Ribbon" : 239,
    "Crystal Earring" : 240,
    "Lv 6 - Curse" : 241,
    "Flower Shard" : 242,
    "Sacred Tree Shard" : 243,
    "Gravitic Necklace" : 244,
    "Magic Life-Crusher Bracelet" : 245,
    "Ancient King's Ring" : 246,
    "Shadowstep Shoes" : 247,
    "Medals x 50" : 248,
    "Gold x 10000" : 249,
    "Weapon Parts" : 250,
    "Key to Layer One" : 251,
    "Tech-Crusher Bracelet" : 252,
    "Key to Layer Two" : 253,
    "Renew Bracelet" : 254,
    "Key to Layer Three" : 255,
    "Mystery Part Deux" : 256,
    "Infinity Earring" : 257,
    "Lv 6 - Shadowus" : 258,
    "Deep Sea Key" : 259,
    "Lv 6 - Wallus" : 260,
    "Infinity Ring" : 261,
    "Laser Barrier Parts" : 262,
    "Lv 6 - Magic Atk Up" : 263,
    "Ancient King's Necklace" : 264,
    "Ancient King's Bracelet" : 265,
    "Lv 6 - Previve" : 266,
    "Ancient King's Earring" : 267,
    "Brawler Elixir" : 268,
    "Gravitic Earring" : 269,
    "Eternity Bracelet" : 270,
    "Gravitic Bracelet" : 271,
    "Missile Upgrade Part A" : 272,
    "Prismatic Cyclone Bracelet" : 273,
    "Renew Ring" : 274,
    "Mystery Part Gamma" : 275,
    "Eternity Ring" : 276,
    "Eternity Necklace" : 277,
    "Life-Crusher Bracelet" : 278,
    "Shield Badge" : 279,
    "Lei" : 280,
    "Infinity Bracelet" : 281,
    "Infinity Necklace" : 282,
    "Coating Part A" : 283,
    "Renew Necklace" : 284,
    "Monk Heart" : 285,
    "Prismatic Wind Bracelet" : 286,
    "Himiko's Earring" : 287,
    "Guardian Heart" : 288,
    "Assassin Heart" : 289,
    "Himiko's Necklace" : 290,
    "Support Magic Heart" : 291,
    "Ancient Emblem - Moon" : 292,
    "Ancient Emblem - Sun" : 293,
    "Ancient Emblem - Void" : 294,
    "Sword Master Heart" : 295,
    "Himiko's Bracelet" : 296,
    "Nene's Bracelet" : 297,
    "Nene's Necklace" : 298,
    "Himiko's Ring" : 299,
    "All-Heart" : 300,
    "Lock-On Upgrade Part A" : 301,
    "Epistle of the King Ghost" : 302,
    "Lock-On Upgrade Part B" : 303,
    "Stomach-Band" : 304,
    "Medals x 30" : 305,
    "Bellybutton Ring of Earth" : 306,
    "Mystery Part Un" : 307,
    "Gold x 5000" : 308,
    "Diamond-Encrusted Ring" : 309,
    "Grand Tribes' Bracelet" : 310,
    "Golden Poo" : 311,
    "Autograph Paper" : 312,
    "Magic Crystal Earring" : 313,
    "Stone-Be-Gone" : 314,
    "Copper Necklace" : 315,
    "Wind Ring" : 316,
    "Ordeal Bracelet" : 317,
    "Fire Necklace" : 318,
    "Heatsink Parts" : 319,
    "Medals x 13" : 320,
    "Blizzard Dragon's Fang" : 321,
    "Amethyst Dragon's Fang" : 322,
    "Phantom Dragon's Fang" : 323,
    "Autographed Manuscript" : 324,
    "Sun Necklace" : 325,
    "Mystery Part Trois" : 326,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "HP Up Elixir" : ItemClassification.useful,
    "Mega Medicine" : ItemClassification.useful,
    "Ancient Warrior's Bracelet" : ItemClassification.useful,
    "Magical Medicine" : ItemClassification.useful,
    "The Way of the Thief" : ItemClassification.useful,
    "Sapphire" : ItemClassification.useful,
    "Sleep Powder" : ItemClassification.useful,
    "Medals x 7" : ItemClassification.useful,
    "Ordeal Ring" : ItemClassification.useful,
    "Medals" : ItemClassification.useful,
    "Medals x 9" : ItemClassification.useful,
    "Grand Shadow Crystal" : ItemClassification.useful,
    "Ordeal Earring" : ItemClassification.useful,
    "Medals x 3" : ItemClassification.useful,
    "Flame Bracelet" : ItemClassification.useful,
    "Devee Idol" : ItemClassification.useful,
    "Ultra Medicine" : ItemClassification.useful,
    "Invisibility Elixir" : ItemClassification.useful,
    "Grand Ruby" : ItemClassification.useful,
    "Mega Magical Medicine" : ItemClassification.useful,
    "Medals x 8" : ItemClassification.useful,
    "Lv 3 - Winda" : ItemClassification.useful,
    "Gold x 2000" : ItemClassification.useful,
    "Broken Eternal Engine" : ItemClassification.useful,
    "Acorn Shoes" : ItemClassification.useful,
    "Eternal Engine Bracelet" : ItemClassification.useful,
    "Kimono Sash" : ItemClassification.useful,
    "Thorn Branch" : ItemClassification.useful,
    "Part of Eternal Engine" : ItemClassification.useful,
    "Prismatic Crystal" : ItemClassification.useful,
    "Iridescent Wind" : ItemClassification.useful,
    "Iridescent Cyclone" : ItemClassification.useful,
    "Medicine" : ItemClassification.useful,
    "Antidote" : ItemClassification.useful,
    "Ruby" : ItemClassification.useful,
    "Stone Bracelet" : ItemClassification.useful,
    "Lv 3 - Reflect" : ItemClassification.useful,
    "Mystery Part Alpha" : ItemClassification.useful,
    "Lv 3 - Anchor" : ItemClassification.useful,
    "Gorgo Elixir" : ItemClassification.useful,
    "Ancient Feather" : ItemClassification.useful,
    "Black Belt" : ItemClassification.useful,
    "Gravitic Ring" : ItemClassification.useful,
    "Eternity Earring" : ItemClassification.useful,
    "Lv 4 - Kelolon" : ItemClassification.useful,
    "Devee Elixir" : ItemClassification.useful,
    "Grand Amethyst" : ItemClassification.useful,
    "Magic Elixir" : ItemClassification.useful,
    "Grand Light Crystal" : ItemClassification.useful,
    "Repeater Weed" : ItemClassification.useful,
    "Zephyr Chocolate" : ItemClassification.useful,
    "Bow Tie" : ItemClassification.useful,
    "Medals x 5" : ItemClassification.useful,
    "Medals x 10" : ItemClassification.useful,
    "Poo Bracelet" : ItemClassification.useful,
    "Cure-All" : ItemClassification.useful,
    "Power-Swap Dart" : ItemClassification.useful,
    "Lv 6 - Groundus" : ItemClassification.useful,
    "Lv 5 - Waterus" : ItemClassification.useful,
    "Chain" : ItemClassification.useful,
    "Medals x 25" : ItemClassification.useful,
    "Grand Tribes' Necklace" : ItemClassification.useful,
    "Alacrity Elixir" : ItemClassification.useful,
    "Mirror Earring" : ItemClassification.useful,
    "Gold x 1000" : ItemClassification.useful,
    "Flawless Sapphire" : ItemClassification.useful,
    "Scarf" : ItemClassification.useful,
    "Gem of Jibral" : ItemClassification.useful,
    "MP Boost Elixir" : ItemClassification.useful,
    "Generalist Heart" : ItemClassification.useful,
    "Mega MP Up Elixir" : ItemClassification.useful,
    "Magic Shoes" : ItemClassification.useful,
    "Flawless Amethyst" : ItemClassification.useful,
    "Lv 6 - Quickus" : ItemClassification.useful,
    "Lv 6 - Zephyrus" : ItemClassification.useful,
    "Sahlia's Cookie" : ItemClassification.useful,
    "Cookie Recipe" : ItemClassification.useful,
    "Kelolon Necklace" : ItemClassification.useful,
    "Eternal Engine Necklace" : ItemClassification.useful,
    "Coating Part B" : ItemClassification.useful,
    "Ghost-Crusher Bracelet" : ItemClassification.useful,
    "Mega HP Up Elixir" : ItemClassification.useful,
    "Ultra Magical Medicine" : ItemClassification.useful,
    "Aurora Droplet" : ItemClassification.useful,
    "Fortification Elixir" : ItemClassification.useful,
    "Medals x 2" : ItemClassification.useful,
    "Eyepatch" : ItemClassification.useful,
    "Forbidden Crystals" : ItemClassification.useful,
    "Shadow Crystal" : ItemClassification.useful,
    "Light Crystal" : ItemClassification.useful,
    "Missile Upgrade Part B" : ItemClassification.useful,
    "Mirror Bracelet" : ItemClassification.useful,
    "Special Gift Card" : ItemClassification.useful,
    "Fire Ring" : ItemClassification.useful,
    "Princess' Kiss" : ItemClassification.useful,
    "Deodorant" : ItemClassification.useful,
    "Lv 3 - Heala" : ItemClassification.useful,
    "Mobility Balm" : ItemClassification.useful,
    "Ancient Phonograph" : ItemClassification.useful,
    "Thorn Grass" : ItemClassification.useful,
    "Kelolon Powder" : ItemClassification.useful,
    "Steadiness Salve" : ItemClassification.useful,
    "Grand Tribes' Earring" : ItemClassification.useful,
    "Grand Tribes' Ring" : ItemClassification.useful,
    "Mega Invisibility Elixir" : ItemClassification.useful,
    "Medals x 20" : ItemClassification.useful,
    "Body Builder's Elixir" : ItemClassification.useful,
    "Banana" : ItemClassification.useful,
    "First-Aid Urn" : ItemClassification.useful,
    "War-Mage Elixir" : ItemClassification.useful,
    "Medals x 4" : ItemClassification.useful,
    "Vitality Elixir" : ItemClassification.useful,
    "Dog Collar" : ItemClassification.useful,
    "Royal's Ring" : ItemClassification.useful,
    "Thorn Vines" : ItemClassification.useful,
    "Stout Garlic" : ItemClassification.useful,
    "Leather Belt" : ItemClassification.useful,
    "Shield Earring" : ItemClassification.useful,
    "Water Earring" : ItemClassification.useful,
    "Grand Emerald" : ItemClassification.useful,
    "Ancient Fossil" : ItemClassification.useful,
    "Lv 4 - Resista" : ItemClassification.useful,
    "Gold x 3000" : ItemClassification.useful,
    "Grand Sapphire" : ItemClassification.useful,
    "Amethyst" : ItemClassification.useful,
    "Mental Surge" : ItemClassification.useful,
    "Shell Earring" : ItemClassification.useful,
    "Shell Badge" : ItemClassification.useful,
    "Phoenix Talon" : ItemClassification.useful,
    "Barrier Magic Heart" : ItemClassification.useful,
    "Gold x 100" : ItemClassification.useful,
    "Phoenix Wing" : ItemClassification.useful,
    "Magical Fortification Elixir" : ItemClassification.useful,
    "Kelolon Elixir" : ItemClassification.useful,
    "Fireplace Key" : ItemClassification.useful,
    "Gold x 300" : ItemClassification.useful,
    "Stone Necklace" : ItemClassification.useful,
    "Bellybutton Ring of Fire" : ItemClassification.useful,
    "Creature Compendium" : ItemClassification.useful,
    "Lv 1 - Flare" : ItemClassification.useful,
    "Stone Earring" : ItemClassification.useful,
    "Cross Trainers" : ItemClassification.useful,
    "Stone Ring" : ItemClassification.useful,
    "Emerald" : ItemClassification.useful,
    "Fresh Garlic" : ItemClassification.useful,
    "Gold x 200" : ItemClassification.useful,
    "Copper Bracelet" : ItemClassification.useful,
    "Gold x 500" : ItemClassification.useful,
    "Copper Earring" : ItemClassification.useful,
    "Bellybutton Ring of Water" : ItemClassification.useful,
    "No-Ghost Device" : ItemClassification.useful,
    "Ancient Warrior's Necklace" : ItemClassification.useful,
    "Lv 1 - Shine" : ItemClassification.useful,
    "Lv 5 - Slowus" : ItemClassification.useful,
    "Lv 6 - Trapfloorus" : ItemClassification.useful,
    "Ancient Warrior's Earring" : ItemClassification.useful,
    "Head Doctor's Office Key" : ItemClassification.useful,
    "Silver Ring" : ItemClassification.useful,
    "Silver Bracelet" : ItemClassification.useful,
    "Magic Crystal Ring" : ItemClassification.useful,
    "Safe Key" : ItemClassification.useful,
    "Black Magic Heart" : ItemClassification.useful,
    "White Magic Heart" : ItemClassification.useful,
    "Silver Necklace" : ItemClassification.useful,
    "Magic Crystal Necklace" : ItemClassification.useful,
    "Lv 5 - Shellus" : ItemClassification.useful,
    "Treasure Chest Key" : ItemClassification.useful,
    "Poison Powder" : ItemClassification.useful,
    "Silver Earring" : ItemClassification.useful,
    "Magic Crystal Bracelet" : ItemClassification.useful,
    "Medals x 6" : ItemClassification.useful,
    "Hexagonal Crystal" : ItemClassification.useful,
    "Lv 3 - Flara" : ItemClassification.useful,
    "Water Necklace" : ItemClassification.useful,
    "Fish-Shaped Key" : ItemClassification.useful,
    "Flip-Flops" : ItemClassification.useful,
    "Earth Bracelet" : ItemClassification.useful,
    "Death Earring" : ItemClassification.useful,
    "Spirit of the Elder Tree" : ItemClassification.useful,
    "Water Ring" : ItemClassification.useful,
    "Lv 4 - Shina" : ItemClassification.useful,
    "Earth Necklace" : ItemClassification.useful,
    "Wind Earring" : ItemClassification.useful,
    "Earth Ring" : ItemClassification.useful,
    "Gabo Leaf" : ItemClassification.useful,
    "Wind Bracelet" : ItemClassification.useful,
    "Lv 2 - Dizzy" : ItemClassification.useful,
    "Lv 2 - Resist" : ItemClassification.useful,
    "Lv 5 - Windus" : ItemClassification.useful,
    "Medals x 40" : ItemClassification.useful,
    "Ordeal Necklace" : ItemClassification.useful,
    "Earth Earring" : ItemClassification.useful,
    "Spark Dragon's Fang" : ItemClassification.useful,
    "Flawless Ruby" : ItemClassification.useful,
    "Flawless Emerald" : ItemClassification.useful,
    "Lv 4 - Cure Paralysis" : ItemClassification.useful,
    "Fire Earring" : ItemClassification.useful,
    "Wind Necklace" : ItemClassification.useful,
    "Water Bracelet" : ItemClassification.useful,
    "Jibral Ring" : ItemClassification.useful,
    "Shabby Book" : ItemClassification.useful,
    "Jibral Earring" : ItemClassification.useful,
    "Lv 4 - Trapfloora" : ItemClassification.useful,
    "Lv 4 - Shadowa" : ItemClassification.useful,
    "Elevator Key" : ItemClassification.useful,
    "Jibral Bracelet" : ItemClassification.useful,
    "Supermetal Necklace" : ItemClassification.useful,
    "Supermetal Earring" : ItemClassification.useful,
    "Shoes of the Ancients" : ItemClassification.useful,
    "Bellybutton Ring of Wind" : ItemClassification.useful,
    "Stone Shoes" : ItemClassification.useful,
    "Ancient Sorcerer's Necklace" : ItemClassification.useful,
    "Moody Dragon's Fang" : ItemClassification.useful,
    "Crystal Ring" : ItemClassification.useful,
    "Renew Earring" : ItemClassification.useful,
    "Shoes of Hermes" : ItemClassification.useful,
    "Ballet Shoes" : ItemClassification.useful,
    "Lv 5 - Shieldus" : ItemClassification.useful,
    "Mystery Part Beta" : ItemClassification.useful,
    "Golden Eternal Engine" : ItemClassification.useful,
    "Medals x 15" : ItemClassification.useful,
    "Kerchief" : ItemClassification.useful,
    "Crystal Bracelet" : ItemClassification.useful,
    "Belt of Hermes" : ItemClassification.useful,
    "Ancient Warrior's Ring" : ItemClassification.useful,
    "Champion's Belt" : ItemClassification.useful,
    "Lv 5 - Flarus" : ItemClassification.useful,
    "Mirror Ring" : ItemClassification.useful,
    "Lv 5 - Regenera" : ItemClassification.useful,
    "Lv 6 - Resistus" : ItemClassification.useful,
    "Lv 6 - Cure-All" : ItemClassification.useful,
    "Lv 6 - Extractus" : ItemClassification.useful,
    "Lv 5 - Erase" : ItemClassification.useful,
    "Lv 5 - Healus" : ItemClassification.useful,
    "Lv 5 - Reflecta" : ItemClassification.useful,
    "Lv 5 - Paralyze" : ItemClassification.useful,
    "Lv 5 - HP Max Up" : ItemClassification.useful,
    "Mirror Necklace" : ItemClassification.useful,
    "Ribbon" : ItemClassification.useful,
    "Crystal Earring" : ItemClassification.useful,
    "Lv 6 - Curse" : ItemClassification.useful,
    "Flower Shard" : ItemClassification.useful,
    "Sacred Tree Shard" : ItemClassification.useful,
    "Gravitic Necklace" : ItemClassification.useful,
    "Magic Life-Crusher Bracelet" : ItemClassification.useful,
    "Ancient King's Ring" : ItemClassification.useful,
    "Shadowstep Shoes" : ItemClassification.useful,
    "Medals x 50" : ItemClassification.useful,
    "Gold x 10000" : ItemClassification.useful,
    "Weapon Parts" : ItemClassification.useful,
    "Key to Layer One" : ItemClassification.useful,
    "Tech-Crusher Bracelet" : ItemClassification.useful,
    "Key to Layer Two" : ItemClassification.useful,
    "Renew Bracelet" : ItemClassification.useful,
    "Key to Layer Three" : ItemClassification.useful,
    "Mystery Part Deux" : ItemClassification.useful,
    "Infinity Earring" : ItemClassification.useful,
    "Lv 6 - Shadowus" : ItemClassification.useful,
    "Deep Sea Key" : ItemClassification.useful,
    "Lv 6 - Wallus" : ItemClassification.useful,
    "Infinity Ring" : ItemClassification.useful,
    "Laser Barrier Parts" : ItemClassification.useful,
    "Lv 6 - Magic Atk Up" : ItemClassification.useful,
    "Ancient King's Necklace" : ItemClassification.useful,
    "Ancient King's Bracelet" : ItemClassification.useful,
    "Lv 6 - Previve" : ItemClassification.useful,
    "Ancient King's Earring" : ItemClassification.useful,
    "Brawler Elixir" : ItemClassification.useful,
    "Gravitic Earring" : ItemClassification.useful,
    "Eternity Bracelet" : ItemClassification.useful,
    "Gravitic Bracelet" : ItemClassification.useful,
    "Missile Upgrade Part A" : ItemClassification.useful,
    "Prismatic Cyclone Bracelet" : ItemClassification.useful,
    "Renew Ring" : ItemClassification.useful,
    "Mystery Part Gamma" : ItemClassification.useful,
    "Eternity Ring" : ItemClassification.useful,
    "Eternity Necklace" : ItemClassification.useful,
    "Life-Crusher Bracelet" : ItemClassification.useful,
    "Shield Badge" : ItemClassification.useful,
    "Lei" : ItemClassification.useful,
    "Infinity Bracelet" : ItemClassification.useful,
    "Infinity Necklace" : ItemClassification.useful,
    "Coating Part A" : ItemClassification.useful,
    "Renew Necklace" : ItemClassification.useful,
    "Monk Heart" : ItemClassification.useful,
    "Prismatic Wind Bracelet" : ItemClassification.useful,
    "Himiko's Earring" : ItemClassification.useful,
    "Guardian Heart" : ItemClassification.useful,
    "Assassin Heart" : ItemClassification.useful,
    "Himiko's Necklace" : ItemClassification.useful,
    "Support Magic Heart" : ItemClassification.useful,
    "Ancient Emblem - Moon" : ItemClassification.useful,
    "Ancient Emblem - Sun" : ItemClassification.useful,
    "Ancient Emblem - Void" : ItemClassification.useful,
    "Sword Master Heart" : ItemClassification.useful,
    "Himiko's Bracelet" : ItemClassification.useful,
    "Nene's Bracelet" : ItemClassification.useful,
    "Nene's Necklace" : ItemClassification.useful,
    "Himiko's Ring" : ItemClassification.useful,
    "All-Heart" : ItemClassification.useful,
    "Lock-On Upgrade Part A" : ItemClassification.useful,
    "Epistle of the King Ghost" : ItemClassification.useful,
    "Lock-On Upgrade Part B" : ItemClassification.useful,
    "Stomach-Band" : ItemClassification.useful,
    "Medals x 30" : ItemClassification.useful,
    "Bellybutton Ring of Earth" : ItemClassification.useful,
    "Mystery Part Un" : ItemClassification.useful,
    "Gold x 5000" : ItemClassification.useful,
    "Diamond-Encrusted Ring" : ItemClassification.useful,
    "Grand Tribes' Bracelet" : ItemClassification.useful,
    "Golden Poo" : ItemClassification.useful,
    "Autograph Paper" : ItemClassification.useful,
    "Magic Crystal Earring" : ItemClassification.useful,
    "Stone-Be-Gone" : ItemClassification.useful,
    "Copper Necklace" : ItemClassification.useful,
    "Wind Ring" : ItemClassification.useful,
    "Ordeal Bracelet" : ItemClassification.useful,
    "Fire Necklace" : ItemClassification.useful,
    "Heatsink Parts" : ItemClassification.useful,
    "Medals x 13" : ItemClassification.useful,
    "Blizzard Dragon's Fang" : ItemClassification.useful,
    "Amethyst Dragon's Fang" : ItemClassification.useful,
    "Phantom Dragon's Fang" : ItemClassification.useful,
    "Autographed Manuscript" : ItemClassification.useful,
    "Sun Necklace" : ItemClassification.useful,
    "Mystery Part Trois" : ItemClassification.useful,
}

class BlueDragonItem(Item):
    game = "Blue Dragon"

def get_random_filler_item_name(world: BlueDragonWorld) -> str:
    return "Nothing"

def create_item_with_correct_classification(world: BlueDragonWorld, name: str) -> BlueDragonItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    return BlueDragonItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: BlueDragonWorld) -> None:
    itempool: list[Item] = []

    if world.options.chestsanity:
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Ancient Warrior's Bracelet"))
        itempool.append(world.create_item("Ancient Warrior's Bracelet"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Flame Bracelet"))
        itempool.append(world.create_item("Flame Bracelet"))
        itempool.append(world.create_item("Devee Idol"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Acorn Shoes"))
        itempool.append(world.create_item("Eternal Engine Bracelet"))
        itempool.append(world.create_item("Kimono Sash"))
        itempool.append(world.create_item("Kimono Sash"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Lv 3 - Reflect"))
        itempool.append(world.create_item("Mystery Part Alpha"))
        itempool.append(world.create_item("Lv 3 - Anchor"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Black Belt"))
        itempool.append(world.create_item("Black Belt"))
        itempool.append(world.create_item("Gravitic Ring"))
        itempool.append(world.create_item("Eternity Earring"))
        itempool.append(world.create_item("Lv 4 - Kelolon"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Zephyr Chocolate"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Poo Bracelet"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Lv 6 - Groundus"))
        itempool.append(world.create_item("Lv 5 - Waterus"))
        itempool.append(world.create_item("Chain"))
        itempool.append(world.create_item("Chain"))
        itempool.append(world.create_item("Medals x 25"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Alacrity Elixir"))
        itempool.append(world.create_item("Mirror Earring"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Scarf"))
        itempool.append(world.create_item("Gem of Jibral"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Lv 6 - Quickus"))
        itempool.append(world.create_item("Lv 6 - Quickus"))
        itempool.append(world.create_item("Lv 6 - Quickus"))
        itempool.append(world.create_item("Lv 6 - Zephyrus"))
        itempool.append(world.create_item("Lv 6 - Zephyrus"))
        itempool.append(world.create_item("Lv 6 - Zephyrus"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Eternal Engine Necklace"))
        itempool.append(world.create_item("Coating Part B"))
        itempool.append(world.create_item("Ghost-Crusher Bracelet"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Fortification Elixir"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Eyepatch"))
        itempool.append(world.create_item("Forbidden Crystals"))
        itempool.append(world.create_item("Forbidden Crystals"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Missile Upgrade Part B"))
        itempool.append(world.create_item("Mirror Bracelet"))
        itempool.append(world.create_item("Special Gift Card"))
        itempool.append(world.create_item("Special Gift Card"))
        itempool.append(world.create_item("Fire Ring"))
        itempool.append(world.create_item("Fire Ring"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Lv 3 - Heala"))
        itempool.append(world.create_item("Lv 3 - Heala"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Ancient Phonograph"))
        itempool.append(world.create_item("Ancient Phonograph"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Grand Tribes' Earring"))
        itempool.append(world.create_item("Grand Tribes' Earring"))
        itempool.append(world.create_item("Grand Tribes' Ring"))
        itempool.append(world.create_item("Grand Tribes' Ring"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Medals x 20"))
        itempool.append(world.create_item("Body Builder's Elixir"))
        itempool.append(world.create_item("Body Builder's Elixir"))
        itempool.append(world.create_item("Banana"))
        itempool.append(world.create_item("First-Aid Urn"))
        itempool.append(world.create_item("War-Mage Elixir"))
        itempool.append(world.create_item("War-Mage Elixir"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Shield Earring"))
        itempool.append(world.create_item("Water Earring"))
        itempool.append(world.create_item("Water Earring"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Lv 4 - Resista"))
        itempool.append(world.create_item("Lv 4 - Resista"))
        itempool.append(world.create_item("Gold x 3000"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Shell Earring"))
        itempool.append(world.create_item("Shell Badge"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Magical Fortification Elixir"))
        itempool.append(world.create_item("Kelolon Elixir"))
        itempool.append(world.create_item("Kelolon Elixir"))
        itempool.append(world.create_item("Fireplace Key"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Bellybutton Ring of Fire"))
        itempool.append(world.create_item("Bellybutton Ring of Fire"))
        itempool.append(world.create_item("Creature Compendium"))
        itempool.append(world.create_item("Lv 1 - Flare"))
        itempool.append(world.create_item("Stone Earring"))
        itempool.append(world.create_item("Cross Trainers"))
        itempool.append(world.create_item("Cross Trainers"))
        itempool.append(world.create_item("Stone Ring"))
        itempool.append(world.create_item("Stone Ring"))
        itempool.append(world.create_item("Emerald"))
        itempool.append(world.create_item("Emerald"))
        itempool.append(world.create_item("Fresh Garlic"))
        itempool.append(world.create_item("Fresh Garlic"))
        itempool.append(world.create_item("Gold x 200"))
        itempool.append(world.create_item("Copper Bracelet"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Copper Earring"))
        itempool.append(world.create_item("Bellybutton Ring of Water"))
        itempool.append(world.create_item("No-Ghost Device"))
        itempool.append(world.create_item("No-Ghost Device"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Lv 1 - Shine"))
        itempool.append(world.create_item("Lv 5 - Slowus"))
        itempool.append(world.create_item("Lv 6 - Trapfloorus"))
        itempool.append(world.create_item("Ancient Warrior's Earring"))
        itempool.append(world.create_item("Ancient Warrior's Earring"))
        itempool.append(world.create_item("Head Doctor's Office Key"))
        itempool.append(world.create_item("Silver Ring"))
        itempool.append(world.create_item("Silver Bracelet"))
        itempool.append(world.create_item("Magic Crystal Ring"))
        itempool.append(world.create_item("Safe Key"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("White Magic Heart"))
        itempool.append(world.create_item("White Magic Heart"))
        itempool.append(world.create_item("Silver Necklace"))
        itempool.append(world.create_item("Magic Crystal Necklace"))
        itempool.append(world.create_item("Lv 5 - Shellus"))
        itempool.append(world.create_item("Treasure Chest Key"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Silver Earring"))
        itempool.append(world.create_item("Magic Crystal Bracelet"))
        itempool.append(world.create_item("Medals x 6"))
        itempool.append(world.create_item("Medals x 6"))
        itempool.append(world.create_item("Hexagonal Crystal"))
        itempool.append(world.create_item("Lv 3 - Flara"))
        itempool.append(world.create_item("Water Necklace"))
        itempool.append(world.create_item("Fish-Shaped Key"))
        itempool.append(world.create_item("Flip-Flops"))
        itempool.append(world.create_item("Earth Bracelet"))
        itempool.append(world.create_item("Death Earring"))
        itempool.append(world.create_item("Spirit of the Elder Tree"))
        itempool.append(world.create_item("Water Ring"))
        itempool.append(world.create_item("Lv 4 - Shina"))
        itempool.append(world.create_item("Earth Necklace"))
        itempool.append(world.create_item("Wind Earring"))
        itempool.append(world.create_item("Earth Ring"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Wind Bracelet"))
        itempool.append(world.create_item("Lv 2 - Dizzy"))
        itempool.append(world.create_item("Lv 2 - Resist"))
        itempool.append(world.create_item("Lv 5 - Windus"))
        itempool.append(world.create_item("Medals x 40"))
        itempool.append(world.create_item("Ordeal Necklace"))
        itempool.append(world.create_item("Earth Earring"))
        itempool.append(world.create_item("Spark Dragon's Fang"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Lv 4 - Cure Paralysis"))
        itempool.append(world.create_item("Fire Earring"))
        itempool.append(world.create_item("Wind Necklace"))
        itempool.append(world.create_item("Wind Necklace"))
        itempool.append(world.create_item("Water Bracelet"))
        itempool.append(world.create_item("Water Bracelet"))
        itempool.append(world.create_item("Jibral Ring"))
        itempool.append(world.create_item("Shabby Book"))
        itempool.append(world.create_item("Jibral Earring"))
        itempool.append(world.create_item("Lv 4 - Trapfloora"))
        itempool.append(world.create_item("Lv 4 - Shadowa"))
        itempool.append(world.create_item("Elevator Key"))
        itempool.append(world.create_item("Jibral Bracelet"))
        itempool.append(world.create_item("Supermetal Necklace"))
        itempool.append(world.create_item("Supermetal Earring"))
        itempool.append(world.create_item("Shoes of the Ancients"))
        itempool.append(world.create_item("Bellybutton Ring of Wind"))
        itempool.append(world.create_item("Stone Shoes"))
        itempool.append(world.create_item("Stone Shoes"))
        itempool.append(world.create_item("Ancient Sorcerer's Necklace"))
        itempool.append(world.create_item("Moody Dragon's Fang"))
        itempool.append(world.create_item("Crystal Ring"))
        itempool.append(world.create_item("Crystal Ring"))
        itempool.append(world.create_item("Renew Earring"))
        itempool.append(world.create_item("Shoes of Hermes"))
        itempool.append(world.create_item("Ballet Shoes"))
        itempool.append(world.create_item("Ballet Shoes"))
        itempool.append(world.create_item("Lv 5 - Shieldus"))
        itempool.append(world.create_item("Mystery Part Beta"))
        itempool.append(world.create_item("Golden Eternal Engine"))
        itempool.append(world.create_item("Medals x 15"))
        itempool.append(world.create_item("Medals x 15"))
        itempool.append(world.create_item("Kerchief"))
        itempool.append(world.create_item("Crystal Bracelet"))
        itempool.append(world.create_item("Crystal Bracelet"))
        itempool.append(world.create_item("Belt of Hermes"))
        itempool.append(world.create_item("Belt of Hermes"))
        itempool.append(world.create_item("Ancient Warrior's Ring"))
        itempool.append(world.create_item("Ancient Warrior's Ring"))
        itempool.append(world.create_item("Champion's Belt"))
        itempool.append(world.create_item("Lv 5 - Flarus"))
        itempool.append(world.create_item("Mirror Ring"))
        itempool.append(world.create_item("Lv 5 - Regenera"))
        itempool.append(world.create_item("Lv 6 - Resistus"))
        itempool.append(world.create_item("Lv 6 - Cure-All"))
        itempool.append(world.create_item("Lv 6 - Extractus"))
        itempool.append(world.create_item("Lv 5 - Erase"))
        itempool.append(world.create_item("Lv 5 - Healus"))
        itempool.append(world.create_item("Lv 5 - Reflecta"))
        itempool.append(world.create_item("Lv 5 - Paralyze"))
        itempool.append(world.create_item("Lv 5 - HP Max Up"))
        itempool.append(world.create_item("Mirror Necklace"))
        itempool.append(world.create_item("Ribbon"))
        itempool.append(world.create_item("Crystal Earring"))
        itempool.append(world.create_item("Lv 6 - Curse"))
        itempool.append(world.create_item("Flower Shard"))
        itempool.append(world.create_item("Sacred Tree Shard"))
        itempool.append(world.create_item("Gravitic Necklace"))
        itempool.append(world.create_item("Magic Life-Crusher Bracelet"))
        itempool.append(world.create_item("Ancient King's Ring"))
        itempool.append(world.create_item("Shadowstep Shoes"))
        itempool.append(world.create_item("Medals x 50"))
        itempool.append(world.create_item("Gold x 10000"))
        itempool.append(world.create_item("Weapon Parts"))
        itempool.append(world.create_item("Key to Layer One"))
        itempool.append(world.create_item("Tech-Crusher Bracelet"))
        itempool.append(world.create_item("Key to Layer Two"))
        itempool.append(world.create_item("Renew Bracelet"))
        itempool.append(world.create_item("Key to Layer Three"))
        itempool.append(world.create_item("Mystery Part Deux"))
        itempool.append(world.create_item("Infinity Earring"))
        itempool.append(world.create_item("Lv 6 - Shadowus"))
        itempool.append(world.create_item("Deep Sea Key"))
        itempool.append(world.create_item("Lv 6 - Wallus"))
        itempool.append(world.create_item("Infinity Ring"))
        itempool.append(world.create_item("Laser Barrier Parts"))
        itempool.append(world.create_item("Lv 6 - Magic Atk Up"))
        itempool.append(world.create_item("Ancient King's Necklace"))
        itempool.append(world.create_item("Ancient King's Bracelet"))
        itempool.append(world.create_item("Lv 6 - Previve"))
        itempool.append(world.create_item("Ancient King's Earring"))
        itempool.append(world.create_item("Brawler Elixir"))
        itempool.append(world.create_item("Gravitic Earring"))
        itempool.append(world.create_item("Eternity Bracelet"))
        itempool.append(world.create_item("Gravitic Bracelet"))
        itempool.append(world.create_item("Missile Upgrade Part A"))
        itempool.append(world.create_item("Prismatic Cyclone Bracelet"))
        itempool.append(world.create_item("Renew Ring"))
        itempool.append(world.create_item("Mystery Part Gamma"))
        itempool.append(world.create_item("Eternity Ring"))
        itempool.append(world.create_item("Eternity Necklace"))
        itempool.append(world.create_item("Life-Crusher Bracelet"))
        itempool.append(world.create_item("Shield Badge"))
        itempool.append(world.create_item("Lei"))
        itempool.append(world.create_item("Infinity Bracelet"))
        itempool.append(world.create_item("Infinity Necklace"))
        itempool.append(world.create_item("Coating Part A"))
        itempool.append(world.create_item("Renew Necklace"))
        itempool.append(world.create_item("Monk Heart"))
        itempool.append(world.create_item("Monk Heart"))
        itempool.append(world.create_item("Prismatic Wind Bracelet"))
        itempool.append(world.create_item("Himiko's Earring"))
        itempool.append(world.create_item("Guardian Heart"))
        itempool.append(world.create_item("Assassin Heart"))
        itempool.append(world.create_item("Himiko's Necklace"))
        itempool.append(world.create_item("Support Magic Heart"))
        itempool.append(world.create_item("Ancient Emblem - Moon"))
        itempool.append(world.create_item("Ancient Emblem - Sun"))
        itempool.append(world.create_item("Ancient Emblem - Void"))
        itempool.append(world.create_item("Sword Master Heart"))
        itempool.append(world.create_item("Himiko's Bracelet"))
        itempool.append(world.create_item("Nene's Bracelet"))
        itempool.append(world.create_item("Nene's Necklace"))
        itempool.append(world.create_item("Himiko's Ring"))
        itempool.append(world.create_item("All-Heart"))
        itempool.append(world.create_item("All-Heart"))
        itempool.append(world.create_item("Lock-On Upgrade Part A"))
        itempool.append(world.create_item("Epistle of the King Ghost"))
        itempool.append(world.create_item("Lock-On Upgrade Part B"))
        itempool.append(world.create_item("Stomach-Band"))
        itempool.append(world.create_item("Medals x 30"))
        itempool.append(world.create_item("Medals x 30"))
        itempool.append(world.create_item("Bellybutton Ring of Earth"))
        itempool.append(world.create_item("Mystery Part Un"))
        itempool.append(world.create_item("Gold x 5000"))
        itempool.append(world.create_item("Diamond-Encrusted Ring"))
        itempool.append(world.create_item("Grand Tribes' Bracelet"))
        itempool.append(world.create_item("Golden Poo"))
        itempool.append(world.create_item("Golden Poo"))
        itempool.append(world.create_item("Autograph Paper"))
        itempool.append(world.create_item("Magic Crystal Earring"))
        itempool.append(world.create_item("Stone-Be-Gone"))
        itempool.append(world.create_item("Copper Necklace"))
        itempool.append(world.create_item("Wind Ring"))
        itempool.append(world.create_item("Ordeal Bracelet"))
        itempool.append(world.create_item("Fire Necklace"))
        itempool.append(world.create_item("Heatsink Parts"))
        itempool.append(world.create_item("Medals x 13"))
        itempool.append(world.create_item("Blizzard Dragon's Fang"))
        itempool.append(world.create_item("Amethyst Dragon's Fang"))
        itempool.append(world.create_item("Phantom Dragon's Fang"))
        itempool.append(world.create_item("Autographed Manuscript"))
        itempool.append(world.create_item("Sun Necklace"))
        itempool.append(world.create_item("Mystery Part Trois"))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    
    world.multiworld.itempool += itempool