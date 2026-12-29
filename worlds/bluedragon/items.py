from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import BlueDragonWorld

ITEM_NAME_TO_ID = {
    "Acorn Shoes" : 0,
    "Alacrity Elixir" : 1,
    "All-Heart" : 2,
    "Amethyst" : 3,
    "Amethyst Dragon's Fang" : 4,
    "Ancient Emblem - Moon" : 5,
    "Ancient Emblem - Sun" : 6,
    "Ancient Emblem - Void" : 7,
    "Ancient Feather" : 8,
    "Ancient Fossil" : 9,
    "Ancient King's Bracelet" : 10,
    "Ancient King's Earring" : 11,
    "Ancient King's Necklace" : 12,
    "Ancient King's Ring" : 13,
    "Ancient Phonograph" : 14,
    "Ancient Sorcerer's Necklace" : 15,
    "Ancient Warrior's Bracelet" : 16,
    "Ancient Warrior's Earring" : 17,
    "Ancient Warrior's Necklace" : 18,
    "Ancient Warrior's Ring" : 19,
    "Antidote" : 20,
    "Assassin Heart" : 21,
    "Aurora Droplet" : 22,
    "Autograph Paper" : 23,
    "Autographed Manuscript" : 24,
    "Ballet Shoes" : 25,
    "Banana" : 26,
    "Barrier Magic Heart" : 27,
    "Bellybutton Ring of Earth" : 28,
    "Bellybutton Ring of Fire" : 29,
    "Bellybutton Ring of Water" : 30,
    "Bellybutton Ring of Wind" : 31,
    "Belt of Hermes" : 32,
    "Black Belt" : 33,
    "Black Magic Heart" : 34,
    "Blizzard Dragon's Fang" : 35,
    "Body Builder's Elixir" : 36,
    "Bow Tie" : 37,
    "Brawler Elixir" : 38,
    "Broken Eternal Engine" : 39,
    "Chain" : 40,
    "Champion's Belt" : 41,
    "Class Assassin - Control" : 42,
    "Class Assassin - Double Strike" : 43,
    "Class Assassin - Jiro - Control" : 44,
    "Class Assassin - Jiro - Double Strike" : 45,
    "Class Assassin - Jiro - Long-Range Attack" : 46,
    "Class Assassin - Jiro - Loot" : 47,
    "Class Assassin - Jiro - Negotiate" : 48,
    "Class Assassin - Jiro - Ninja Swiftness" : 49,
    "Class Assassin - Jiro - Security" : 50,
    "Class Assassin - Jiro - Steal" : 51,
    "Class Assassin - Jiro - Stealth" : 52,
    "Class Assassin - Jiro - Stun Bomb" : 53,
    "Class Assassin - Jiro - Surprise" : 54,
    "Class Assassin - Jiro - Treasure Hunt" : 55,
    "Class Assassin - Kluke - Control" : 56,
    "Class Assassin - Kluke - Double Strike" : 57,
    "Class Assassin - Kluke - Long-Range Attack" : 58,
    "Class Assassin - Kluke - Loot" : 59,
    "Class Assassin - Kluke - Negotiate" : 60,
    "Class Assassin - Kluke - Ninja Swiftness" : 61,
    "Class Assassin - Kluke - Security" : 62,
    "Class Assassin - Kluke - Steal" : 63,
    "Class Assassin - Kluke - Stealth" : 64,
    "Class Assassin - Kluke - Stun Bomb" : 65,
    "Class Assassin - Kluke - Surprise" : 66,
    "Class Assassin - Kluke - Treasure Hunt" : 67,
    "Class Assassin - Long-Range Attack" : 68,
    "Class Assassin - Loot" : 69,
    "Class Assassin - Marumaro - Control" : 70,
    "Class Assassin - Marumaro - Double Strike" : 71,
    "Class Assassin - Marumaro - Long-Range Attack" : 72,
    "Class Assassin - Marumaro - Loot" : 73,
    "Class Assassin - Marumaro - Negotiate" : 74,
    "Class Assassin - Marumaro - Ninja Swiftness" : 75,
    "Class Assassin - Marumaro - Security" : 76,
    "Class Assassin - Marumaro - Steal" : 77,
    "Class Assassin - Marumaro - Stealth" : 78,
    "Class Assassin - Marumaro - Stun Bomb" : 79,
    "Class Assassin - Marumaro - Surprise" : 80,
    "Class Assassin - Marumaro - Treasure Hunt" : 81,
    "Class Assassin - Negotiate" : 82,
    "Class Assassin - Ninja Swiftness" : 83,
    "Class Assassin - Security" : 84,
    "Class Assassin - Shu - Control" : 85,
    "Class Assassin - Shu - Double Strike" : 86,
    "Class Assassin - Shu - Long-Range Attack" : 87,
    "Class Assassin - Shu - Loot" : 88,
    "Class Assassin - Shu - Negotiate" : 89,
    "Class Assassin - Shu - Ninja Swiftness" : 90,
    "Class Assassin - Shu - Security" : 91,
    "Class Assassin - Shu - Steal" : 92,
    "Class Assassin - Shu - Stealth" : 93,
    "Class Assassin - Shu - Stun Bomb" : 94,
    "Class Assassin - Shu - Surprise" : 95,
    "Class Assassin - Shu - Treasure Hunt" : 96,
    "Class Assassin - Steal" : 97,
    "Class Assassin - Stealth" : 98,
    "Class Assassin - Stun Bomb" : 99,
    "Class Assassin - Surprise" : 100,
    "Class Assassin - Treasure Hunt" : 101,
    "Class Assassin - Zola - Control" : 102,
    "Class Assassin - Zola - Double Strike" : 103,
    "Class Assassin - Zola - Long-Range Attack" : 104,
    "Class Assassin - Zola - Loot" : 105,
    "Class Assassin - Zola - Negotiate" : 106,
    "Class Assassin - Zola - Ninja Swiftness" : 107,
    "Class Assassin - Zola - Security" : 108,
    "Class Assassin - Zola - Steal" : 109,
    "Class Assassin - Zola - Stealth" : 110,
    "Class Assassin - Zola - Stun Bomb" : 111,
    "Class Assassin - Zola - Surprise" : 112,
    "Class Assassin - Zola - Treasure Hunt" : 113,
    "Class Barrier Magic - Barrier Magic LV 1" : 114,
    "Class Barrier Magic - Barrier Magic LV 2" : 115,
    "Class Barrier Magic - Barrier Magic LV 3" : 116,
    "Class Barrier Magic - Barrier Magic LV 4" : 117,
    "Class Barrier Magic - Barrier Magic LV 5" : 118,
    "Class Barrier Magic - Barrier Magic LV 6" : 119,
    "Class Barrier Magic - Distress Barrier" : 120,
    "Class Barrier Magic - Field Barrier 1" : 121,
    "Class Barrier Magic - Field Barrier 2" : 122,
    "Class Barrier Magic - Field Barrier 3" : 123,
    "Class Barrier Magic - Jiro - Barrier Magic LV 1" : 124,
    "Class Barrier Magic - Jiro - Barrier Magic LV 2" : 125,
    "Class Barrier Magic - Jiro - Barrier Magic LV 3" : 126,
    "Class Barrier Magic - Jiro - Barrier Magic LV 4" : 127,
    "Class Barrier Magic - Jiro - Barrier Magic LV 5" : 128,
    "Class Barrier Magic - Jiro - Barrier Magic LV 6" : 129,
    "Class Barrier Magic - Jiro - Distress Barrier" : 130,
    "Class Barrier Magic - Jiro - Field Barrier 1" : 131,
    "Class Barrier Magic - Jiro - Field Barrier 2" : 132,
    "Class Barrier Magic - Jiro - Field Barrier 3" : 133,
    "Class Barrier Magic - Jiro - Magic Fence" : 134,
    "Class Barrier Magic - Kluke - Barrier Magic LV 1" : 135,
    "Class Barrier Magic - Kluke - Barrier Magic LV 2" : 136,
    "Class Barrier Magic - Kluke - Barrier Magic LV 3" : 137,
    "Class Barrier Magic - Kluke - Barrier Magic LV 4" : 138,
    "Class Barrier Magic - Kluke - Barrier Magic LV 5" : 139,
    "Class Barrier Magic - Kluke - Barrier Magic LV 6" : 140,
    "Class Barrier Magic - Kluke - Distress Barrier" : 141,
    "Class Barrier Magic - Kluke - Field Barrier 1" : 142,
    "Class Barrier Magic - Kluke - Field Barrier 2" : 143,
    "Class Barrier Magic - Kluke - Field Barrier 3" : 144,
    "Class Barrier Magic - Kluke - Magic Fence" : 145,
    "Class Barrier Magic - Magic Fence" : 146,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 1" : 147,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 2" : 148,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 3" : 149,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 4" : 150,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 5" : 151,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 6" : 152,
    "Class Barrier Magic - Marumaro - Distress Barrier" : 153,
    "Class Barrier Magic - Marumaro - Field Barrier 1" : 154,
    "Class Barrier Magic - Marumaro - Field Barrier 2" : 155,
    "Class Barrier Magic - Marumaro - Field Barrier 3" : 156,
    "Class Barrier Magic - Marumaro - Magic Fence" : 157,
    "Class Barrier Magic - Shu - Barrier Magic LV 1" : 158,
    "Class Barrier Magic - Shu - Barrier Magic LV 2" : 159,
    "Class Barrier Magic - Shu - Barrier Magic LV 3" : 160,
    "Class Barrier Magic - Shu - Barrier Magic LV 4" : 161,
    "Class Barrier Magic - Shu - Barrier Magic LV 5" : 162,
    "Class Barrier Magic - Shu - Barrier Magic LV 6" : 163,
    "Class Barrier Magic - Shu - Distress Barrier" : 164,
    "Class Barrier Magic - Shu - Field Barrier 1" : 165,
    "Class Barrier Magic - Shu - Field Barrier 2" : 166,
    "Class Barrier Magic - Shu - Field Barrier 3" : 167,
    "Class Barrier Magic - Shu - Magic Fence" : 168,
    "Class Barrier Magic - Zola - Barrier Magic LV 1" : 169,
    "Class Barrier Magic - Zola - Barrier Magic LV 2" : 170,
    "Class Barrier Magic - Zola - Barrier Magic LV 3" : 171,
    "Class Barrier Magic - Zola - Barrier Magic LV 4" : 172,
    "Class Barrier Magic - Zola - Barrier Magic LV 5" : 173,
    "Class Barrier Magic - Zola - Barrier Magic LV 6" : 174,
    "Class Barrier Magic - Zola - Distress Barrier" : 175,
    "Class Barrier Magic - Zola - Field Barrier 1" : 176,
    "Class Barrier Magic - Zola - Field Barrier 2" : 177,
    "Class Barrier Magic - Zola - Field Barrier 3" : 178,
    "Class Barrier Magic - Zola - Magic Fence" : 179,
    "Class Black Magic - Black Magic LV 1" : 180,
    "Class Black Magic - Black Magic LV 2" : 181,
    "Class Black Magic - Black Magic LV 3" : 182,
    "Class Black Magic - Black Magic LV 4" : 183,
    "Class Black Magic - Black Magic LV 5" : 184,
    "Class Black Magic - Black Magic LV 6" : 185,
    "Class Black Magic - Boost Max MP +25%" : 186,
    "Class Black Magic - Boost Max MP +50%" : 187,
    "Class Black Magic - Jiro - Black Magic LV 1" : 188,
    "Class Black Magic - Jiro - Black Magic LV 2" : 189,
    "Class Black Magic - Jiro - Black Magic LV 3" : 190,
    "Class Black Magic - Jiro - Black Magic LV 4" : 191,
    "Class Black Magic - Jiro - Black Magic LV 5" : 192,
    "Class Black Magic - Jiro - Black Magic LV 6" : 193,
    "Class Black Magic - Jiro - Boost Max MP +25%" : 194,
    "Class Black Magic - Jiro - Boost Max MP +50%" : 195,
    "Class Black Magic - Jiro - Regenerate MP" : 196,
    "Class Black Magic - Kluke - Black Magic LV 1" : 197,
    "Class Black Magic - Kluke - Black Magic LV 2" : 198,
    "Class Black Magic - Kluke - Black Magic LV 3" : 199,
    "Class Black Magic - Kluke - Black Magic LV 4" : 200,
    "Class Black Magic - Kluke - Black Magic LV 5" : 201,
    "Class Black Magic - Kluke - Black Magic LV 6" : 202,
    "Class Black Magic - Kluke - Boost Max MP +25%" : 203,
    "Class Black Magic - Kluke - Boost Max MP +50%" : 204,
    "Class Black Magic - Kluke - Regenerate MP" : 205,
    "Class Black Magic - Marumaro - Black Magic LV 1" : 206,
    "Class Black Magic - Marumaro - Black Magic LV 2" : 207,
    "Class Black Magic - Marumaro - Black Magic LV 3" : 208,
    "Class Black Magic - Marumaro - Black Magic LV 4" : 209,
    "Class Black Magic - Marumaro - Black Magic LV 5" : 210,
    "Class Black Magic - Marumaro - Black Magic LV 6" : 211,
    "Class Black Magic - Marumaro - Boost Max MP +25%" : 212,
    "Class Black Magic - Marumaro - Boost Max MP +50%" : 213,
    "Class Black Magic - Marumaro - Regenerate MP" : 214,
    "Class Black Magic - Regenerate MP" : 215,
    "Class Black Magic - Shu - Black Magic LV 1" : 216,
    "Class Black Magic - Shu - Black Magic LV 2" : 217,
    "Class Black Magic - Shu - Black Magic LV 3" : 218,
    "Class Black Magic - Shu - Black Magic LV 4" : 219,
    "Class Black Magic - Shu - Black Magic LV 5" : 220,
    "Class Black Magic - Shu - Black Magic LV 6" : 221,
    "Class Black Magic - Shu - Boost Max MP +25%" : 222,
    "Class Black Magic - Shu - Boost Max MP +50%" : 223,
    "Class Black Magic - Shu - Regenerate MP" : 224,
    "Class Black Magic - Zola - Black Magic LV 1" : 225,
    "Class Black Magic - Zola - Black Magic LV 2" : 226,
    "Class Black Magic - Zola - Black Magic LV 3" : 227,
    "Class Black Magic - Zola - Black Magic LV 4" : 228,
    "Class Black Magic - Zola - Black Magic LV 5" : 229,
    "Class Black Magic - Zola - Black Magic LV 6" : 230,
    "Class Black Magic - Zola - Boost Max MP +25%" : 231,
    "Class Black Magic - Zola - Boost Max MP +50%" : 232,
    "Class Black Magic - Zola - Regenerate MP" : 233,
    "Class Generalist - Accessory +1" : 234,
    "Class Generalist - Accessory +2" : 235,
    "Class Generalist - Accessory +3" : 236,
    "Class Generalist - Jiro - Accessory +1" : 237,
    "Class Generalist - Jiro - Accessory +2" : 238,
    "Class Generalist - Jiro - Accessory +3" : 239,
    "Class Generalist - Jiro - Skill +2" : 240,
    "Class Generalist - Jiro - Skill +3" : 241,
    "Class Generalist - Jiro - Skill +4" : 242,
    "Class Generalist - Jiro - Skill +5" : 243,
    "Class Generalist - Jiro - Skill +6" : 244,
    "Class Generalist - Jiro - Skill +7" : 245,
    "Class Generalist - Jiro - Skill +8" : 246,
    "Class Generalist - Kluke - Accessory +1" : 247,
    "Class Generalist - Kluke - Accessory +2" : 248,
    "Class Generalist - Kluke - Accessory +3" : 249,
    "Class Generalist - Kluke - Skill +2" : 250,
    "Class Generalist - Kluke - Skill +3" : 251,
    "Class Generalist - Kluke - Skill +4" : 252,
    "Class Generalist - Kluke - Skill +5" : 253,
    "Class Generalist - Kluke - Skill +6" : 254,
    "Class Generalist - Kluke - Skill +7" : 255,
    "Class Generalist - Kluke - Skill +8" : 256,
    "Class Generalist - Marumaro - Accessory +1" : 257,
    "Class Generalist - Marumaro - Accessory +2" : 258,
    "Class Generalist - Marumaro - Accessory +3" : 259,
    "Class Generalist - Marumaro - Skill +2" : 260,
    "Class Generalist - Marumaro - Skill +3" : 261,
    "Class Generalist - Marumaro - Skill +4" : 262,
    "Class Generalist - Marumaro - Skill +5" : 263,
    "Class Generalist - Marumaro - Skill +6" : 264,
    "Class Generalist - Marumaro - Skill +7" : 265,
    "Class Generalist - Marumaro - Skill +8" : 266,
    "Class Generalist - Shu - Accessory +1" : 267,
    "Class Generalist - Shu - Accessory +2" : 268,
    "Class Generalist - Shu - Accessory +3" : 269,
    "Class Generalist - Shu - Skill +2" : 270,
    "Class Generalist - Shu - Skill +3" : 271,
    "Class Generalist - Shu - Skill +4" : 272,
    "Class Generalist - Shu - Skill +5" : 273,
    "Class Generalist - Shu - Skill +6" : 274,
    "Class Generalist - Shu - Skill +7" : 275,
    "Class Generalist - Shu - Skill +8" : 276,
    "Class Generalist - Skill +2" : 277,
    "Class Generalist - Skill +3" : 278,
    "Class Generalist - Skill +4" : 279,
    "Class Generalist - Skill +5" : 280,
    "Class Generalist - Skill +6" : 281,
    "Class Generalist - Skill +7" : 282,
    "Class Generalist - Skill +8" : 283,
    "Class Generalist - Zola - Accessory +1" : 284,
    "Class Generalist - Zola - Accessory +2" : 285,
    "Class Generalist - Zola - Accessory +3" : 286,
    "Class Generalist - Zola - Skill +2" : 287,
    "Class Generalist - Zola - Skill +3" : 288,
    "Class Generalist - Zola - Skill +4" : 289,
    "Class Generalist - Zola - Skill +5" : 290,
    "Class Generalist - Zola - Skill +6" : 291,
    "Class Generalist - Zola - Skill +7" : 292,
    "Class Generalist - Zola - Skill +8" : 293,
    "Class Guardian - Berserker" : 294,
    "Class Guardian - Boost Max HP +25%" : 295,
    "Class Guardian - Boost Max HP +50%" : 296,
    "Class Guardian - Caution" : 297,
    "Class Guardian - Charged Defense" : 298,
    "Class Guardian - Endure" : 299,
    "Class Guardian - Guard" : 300,
    "Class Guardian - Jiro - Berserker" : 301,
    "Class Guardian - Jiro - Boost Max HP +25%" : 302,
    "Class Guardian - Jiro - Boost Max HP +50%" : 303,
    "Class Guardian - Jiro - Caution" : 304,
    "Class Guardian - Jiro - Charged Defense" : 305,
    "Class Guardian - Jiro - Endure" : 306,
    "Class Guardian - Jiro - Guard" : 307,
    "Class Guardian - Jiro - Magic Defense Up" : 308,
    "Class Guardian - Jiro - Sentinel Shield" : 309,
    "Class Guardian - Jiro - Total Guard" : 310,
    "Class Guardian - Jiro - Vigilance" : 311,
    "Class Guardian - Kluke - Berserker" : 312,
    "Class Guardian - Kluke - Boost Max HP +25%" : 313,
    "Class Guardian - Kluke - Boost Max HP +50%" : 314,
    "Class Guardian - Kluke - Caution" : 315,
    "Class Guardian - Kluke - Charged Defense" : 316,
    "Class Guardian - Kluke - Endure" : 317,
    "Class Guardian - Kluke - Guard" : 318,
    "Class Guardian - Kluke - Magic Defense Up" : 319,
    "Class Guardian - Kluke - Sentinel Shield" : 320,
    "Class Guardian - Kluke - Total Guard" : 321,
    "Class Guardian - Kluke - Vigilance" : 322,
    "Class Guardian - Magic Defense Up" : 323,
    "Class Guardian - Marumaro - Berserker" : 324,
    "Class Guardian - Marumaro - Boost Max HP +25%" : 325,
    "Class Guardian - Marumaro - Boost Max HP +50%" : 326,
    "Class Guardian - Marumaro - Caution" : 327,
    "Class Guardian - Marumaro - Charged Defense" : 328,
    "Class Guardian - Marumaro - Endure" : 329,
    "Class Guardian - Marumaro - Guard" : 330,
    "Class Guardian - Marumaro - Magic Defense Up" : 331,
    "Class Guardian - Marumaro - Sentinel Shield" : 332,
    "Class Guardian - Marumaro - Total Guard" : 333,
    "Class Guardian - Marumaro - Vigilance" : 334,
    "Class Guardian - Sentinel Shield" : 335,
    "Class Guardian - Shu - Berserker" : 336,
    "Class Guardian - Shu - Boost Max HP +25%" : 337,
    "Class Guardian - Shu - Boost Max HP +50%" : 338,
    "Class Guardian - Shu - Caution" : 339,
    "Class Guardian - Shu - Charged Defense" : 340,
    "Class Guardian - Shu - Endure" : 341,
    "Class Guardian - Shu - Guard" : 342,
    "Class Guardian - Shu - Magic Defense Up" : 343,
    "Class Guardian - Shu - Sentinel Shield" : 344,
    "Class Guardian - Shu - Total Guard" : 345,
    "Class Guardian - Shu - Vigilance" : 346,
    "Class Guardian - Total Guard" : 347,
    "Class Guardian - Vigilance" : 348,
    "Class Guardian - Zola - Berserker" : 349,
    "Class Guardian - Zola - Boost Max HP +25%" : 350,
    "Class Guardian - Zola - Boost Max HP +50%" : 351,
    "Class Guardian - Zola - Caution" : 352,
    "Class Guardian - Zola - Charged Defense" : 353,
    "Class Guardian - Zola - Endure" : 354,
    "Class Guardian - Zola - Guard" : 355,
    "Class Guardian - Zola - Magic Defense Up" : 356,
    "Class Guardian - Zola - Sentinel Shield" : 357,
    "Class Guardian - Zola - Total Guard" : 358,
    "Class Guardian - Zola - Vigilance" : 359,
    "Class Monk - Absolute Counterattack" : 360,
    "Class Monk - Attack Amp" : 361,
    "Class Monk - Attract Aura" : 362,
    "Class Monk - Battle Essence" : 363,
    "Class Monk - Charged Attack" : 364,
    "Class Monk - Counterattack Boost" : 365,
    "Class Monk - Critical Hit Lift" : 366,
    "Class Monk - Jiro - Absolute Counterattack" : 367,
    "Class Monk - Jiro - Attack Amp" : 368,
    "Class Monk - Jiro - Attract Aura" : 369,
    "Class Monk - Jiro - Battle Essence" : 370,
    "Class Monk - Jiro - Charged Attack" : 371,
    "Class Monk - Jiro - Counterattack Boost" : 372,
    "Class Monk - Jiro - Critical Hit Lift" : 373,
    "Class Monk - Jiro - Less Is More" : 374,
    "Class Monk - Jiro - Meditation" : 375,
    "Class Monk - Jiro - Repel Aura" : 376,
    "Class Monk - Kluke - Absolute Counterattack" : 377,
    "Class Monk - Kluke - Attack Amp" : 378,
    "Class Monk - Kluke - Attract Aura" : 379,
    "Class Monk - Kluke - Battle Essence" : 380,
    "Class Monk - Kluke - Charged Attack" : 381,
    "Class Monk - Kluke - Counterattack Boost" : 382,
    "Class Monk - Kluke - Critical Hit Lift" : 383,
    "Class Monk - Kluke - Less Is More" : 384,
    "Class Monk - Kluke - Meditation" : 385,
    "Class Monk - Kluke - Repel Aura" : 386,
    "Class Monk - Less Is More" : 387,
    "Class Monk - Marumaro - Absolute Counterattack" : 388,
    "Class Monk - Marumaro - Attack Amp" : 389,
    "Class Monk - Marumaro - Attract Aura" : 390,
    "Class Monk - Marumaro - Battle Essence" : 391,
    "Class Monk - Marumaro - Charged Attack" : 392,
    "Class Monk - Marumaro - Counterattack Boost" : 393,
    "Class Monk - Marumaro - Critical Hit Lift" : 394,
    "Class Monk - Marumaro - Less Is More" : 395,
    "Class Monk - Marumaro - Meditation" : 396,
    "Class Monk - Marumaro - Repel Aura" : 397,
    "Class Monk - Meditation" : 398,
    "Class Monk - Repel Aura" : 399,
    "Class Monk - Shu - Absolute Counterattack" : 400,
    "Class Monk - Shu - Attack Amp" : 401,
    "Class Monk - Shu - Attract Aura" : 402,
    "Class Monk - Shu - Battle Essence" : 403,
    "Class Monk - Shu - Charged Attack" : 404,
    "Class Monk - Shu - Counterattack Boost" : 405,
    "Class Monk - Shu - Critical Hit Lift" : 406,
    "Class Monk - Shu - Less Is More" : 407,
    "Class Monk - Shu - Meditation" : 408,
    "Class Monk - Shu - Repel Aura" : 409,
    "Class Monk - Zola - Absolute Counterattack" : 410,
    "Class Monk - Zola - Attack Amp" : 411,
    "Class Monk - Zola - Attract Aura" : 412,
    "Class Monk - Zola - Battle Essence" : 413,
    "Class Monk - Zola - Charged Attack" : 414,
    "Class Monk - Zola - Counterattack Boost" : 415,
    "Class Monk - Zola - Critical Hit Lift" : 416,
    "Class Monk - Zola - Less Is More" : 417,
    "Class Monk - Zola - Meditation" : 418,
    "Class Monk - Zola - Repel Aura" : 419,
    "Class Support Magic - Double-Cast" : 420,
    "Class Support Magic - Jiro - Double-Cast" : 421,
    "Class Support Magic - Jiro - Magic Essence" : 422,
    "Class Support Magic - Jiro - Spell Duration +50%" : 423,
    "Class Support Magic - Jiro - Support Magic LV 1" : 424,
    "Class Support Magic - Jiro - Support Magic LV 2" : 425,
    "Class Support Magic - Jiro - Support Magic LV 3" : 426,
    "Class Support Magic - Jiro - Support Magic LV 4" : 427,
    "Class Support Magic - Jiro - Support Magic LV 5" : 428,
    "Class Support Magic - Jiro - Support Magic LV 6" : 429,
    "Class Support Magic - Kluke - Double-Cast" : 430,
    "Class Support Magic - Kluke - Magic Essence" : 431,
    "Class Support Magic - Kluke - Spell Duration +50%" : 432,
    "Class Support Magic - Kluke - Support Magic LV 1" : 433,
    "Class Support Magic - Kluke - Support Magic LV 2" : 434,
    "Class Support Magic - Kluke - Support Magic LV 3" : 435,
    "Class Support Magic - Kluke - Support Magic LV 4" : 436,
    "Class Support Magic - Kluke - Support Magic LV 5" : 437,
    "Class Support Magic - Kluke - Support Magic LV 6" : 438,
    "Class Support Magic - Magic Essence" : 439,
    "Class Support Magic - Marumaro - Double-Cast" : 440,
    "Class Support Magic - Marumaro - Magic Essence" : 441,
    "Class Support Magic - Marumaro - Spell Duration +50%" : 442,
    "Class Support Magic - Marumaro - Support Magic LV 1" : 443,
    "Class Support Magic - Marumaro - Support Magic LV 2" : 444,
    "Class Support Magic - Marumaro - Support Magic LV 3" : 445,
    "Class Support Magic - Marumaro - Support Magic LV 4" : 446,
    "Class Support Magic - Marumaro - Support Magic LV 5" : 447,
    "Class Support Magic - Marumaro - Support Magic LV 6" : 448,
    "Class Support Magic - Shu - Double-Cast" : 449,
    "Class Support Magic - Shu - Magic Essence" : 450,
    "Class Support Magic - Shu - Spell Duration +50%" : 451,
    "Class Support Magic - Shu - Support Magic LV 1" : 452,
    "Class Support Magic - Shu - Support Magic LV 2" : 453,
    "Class Support Magic - Shu - Support Magic LV 3" : 454,
    "Class Support Magic - Shu - Support Magic LV 4" : 455,
    "Class Support Magic - Shu - Support Magic LV 5" : 456,
    "Class Support Magic - Shu - Support Magic LV 6" : 457,
    "Class Support Magic - Spell Duration +50%" : 458,
    "Class Support Magic - Support Magic LV 1" : 459,
    "Class Support Magic - Support Magic LV 2" : 460,
    "Class Support Magic - Support Magic LV 3" : 461,
    "Class Support Magic - Support Magic LV 4" : 462,
    "Class Support Magic - Support Magic LV 5" : 463,
    "Class Support Magic - Support Magic LV 6" : 464,
    "Class Support Magic - Zola - Double-Cast" : 465,
    "Class Support Magic - Zola - Magic Essence" : 466,
    "Class Support Magic - Zola - Spell Duration +50%" : 467,
    "Class Support Magic - Zola - Support Magic LV 1" : 468,
    "Class Support Magic - Zola - Support Magic LV 2" : 469,
    "Class Support Magic - Zola - Support Magic LV 3" : 470,
    "Class Support Magic - Zola - Support Magic LV 4" : 471,
    "Class Support Magic - Zola - Support Magic LV 5" : 472,
    "Class Support Magic - Zola - Support Magic LV 6" : 473,
    "Class Sword Master - Absorb HP" : 474,
    "Class Sword Master - Absorb MP" : 475,
    "Class Sword Master - Boost Critical Damage" : 476,
    "Class Sword Master - Jiro - Absorb HP" : 477,
    "Class Sword Master - Jiro - Absorb MP" : 478,
    "Class Sword Master - Jiro - Boost Critical Damage" : 479,
    "Class Sword Master - Jiro - Magic Sword LV 1" : 480,
    "Class Sword Master - Jiro - Magic Sword LV 2" : 481,
    "Class Sword Master - Jiro - Magic Sword LV 3" : 482,
    "Class Sword Master - Jiro - Magic Sword LV 4" : 483,
    "Class Sword Master - Jiro - Magic Sword LV 5" : 484,
    "Class Sword Master - Jiro - Magic Sword LV 6" : 485,
    "Class Sword Master - Jiro - Mow Down 1" : 486,
    "Class Sword Master - Jiro - Mow Down 2" : 487,
    "Class Sword Master - Kluke - Absorb HP" : 488,
    "Class Sword Master - Kluke - Absorb MP" : 489,
    "Class Sword Master - Kluke - Boost Critical Damage" : 490,
    "Class Sword Master - Kluke - Magic Sword LV 1" : 491,
    "Class Sword Master - Kluke - Magic Sword LV 2" : 492,
    "Class Sword Master - Kluke - Magic Sword LV 3" : 493,
    "Class Sword Master - Kluke - Magic Sword LV 4" : 494,
    "Class Sword Master - Kluke - Magic Sword LV 5" : 495,
    "Class Sword Master - Kluke - Magic Sword LV 6" : 496,
    "Class Sword Master - Kluke - Mow Down 1" : 497,
    "Class Sword Master - Kluke - Mow Down 2" : 498,
    "Class Sword Master - Magic Sword LV 1" : 499,
    "Class Sword Master - Magic Sword LV 2" : 500,
    "Class Sword Master - Magic Sword LV 3" : 501,
    "Class Sword Master - Magic Sword LV 4" : 502,
    "Class Sword Master - Magic Sword LV 5" : 503,
    "Class Sword Master - Magic Sword LV 6" : 504,
    "Class Sword Master - Marumaro - Absorb HP" : 505,
    "Class Sword Master - Marumaro - Absorb MP" : 506,
    "Class Sword Master - Marumaro - Boost Critical Damage" : 507,
    "Class Sword Master - Marumaro - Magic Sword LV 1" : 508,
    "Class Sword Master - Marumaro - Magic Sword LV 2" : 509,
    "Class Sword Master - Marumaro - Magic Sword LV 3" : 510,
    "Class Sword Master - Marumaro - Magic Sword LV 4" : 511,
    "Class Sword Master - Marumaro - Magic Sword LV 5" : 512,
    "Class Sword Master - Marumaro - Magic Sword LV 6" : 513,
    "Class Sword Master - Marumaro - Mow Down 1" : 514,
    "Class Sword Master - Marumaro - Mow Down 2" : 515,
    "Class Sword Master - Mow Down 1" : 516,
    "Class Sword Master - Mow Down 2" : 517,
    "Class Sword Master - Shu - Absorb HP" : 518,
    "Class Sword Master - Shu - Absorb MP" : 519,
    "Class Sword Master - Shu - Boost Critical Damage" : 520,
    "Class Sword Master - Shu - Magic Sword LV 1" : 521,
    "Class Sword Master - Shu - Magic Sword LV 2" : 522,
    "Class Sword Master - Shu - Magic Sword LV 3" : 523,
    "Class Sword Master - Shu - Magic Sword LV 4" : 524,
    "Class Sword Master - Shu - Magic Sword LV 5" : 525,
    "Class Sword Master - Shu - Magic Sword LV 6" : 526,
    "Class Sword Master - Shu - Mow Down 1" : 527,
    "Class Sword Master - Shu - Mow Down 2" : 528,
    "Class Sword Master - Zola - Absorb HP" : 529,
    "Class Sword Master - Zola - Absorb MP" : 530,
    "Class Sword Master - Zola - Boost Critical Damage" : 531,
    "Class Sword Master - Zola - Magic Sword LV 1" : 532,
    "Class Sword Master - Zola - Magic Sword LV 2" : 533,
    "Class Sword Master - Zola - Magic Sword LV 3" : 534,
    "Class Sword Master - Zola - Magic Sword LV 4" : 535,
    "Class Sword Master - Zola - Magic Sword LV 5" : 536,
    "Class Sword Master - Zola - Magic Sword LV 6" : 537,
    "Class Sword Master - Zola - Mow Down 1" : 538,
    "Class Sword Master - Zola - Mow Down 2" : 539,
    "Class White Magic - Double Item" : 540,
    "Class White Magic - Enhance Item Effect" : 541,
    "Class White Magic - Jiro - Double Item" : 542,
    "Class White Magic - Jiro - Enhance Item Effect" : 543,
    "Class White Magic - Jiro - Quick Magic Charge" : 544,
    "Class White Magic - Jiro - Regenerate HP" : 545,
    "Class White Magic - Jiro - Resurrection" : 546,
    "Class White Magic - Jiro - White Magic LV 1" : 547,
    "Class White Magic - Jiro - White Magic LV 2" : 548,
    "Class White Magic - Jiro - White Magic LV 3" : 549,
    "Class White Magic - Jiro - White Magic LV 4" : 550,
    "Class White Magic - Jiro - White Magic LV 5" : 551,
    "Class White Magic - Jiro - White Magic LV 6" : 552,
    "Class White Magic - Kluke - Double Item" : 553,
    "Class White Magic - Kluke - Enhance Item Effect" : 554,
    "Class White Magic - Kluke - Quick Magic Charge" : 555,
    "Class White Magic - Kluke - Regenerate HP" : 556,
    "Class White Magic - Kluke - Resurrection" : 557,
    "Class White Magic - Kluke - White Magic LV 1" : 558,
    "Class White Magic - Kluke - White Magic LV 2" : 559,
    "Class White Magic - Kluke - White Magic LV 3" : 560,
    "Class White Magic - Kluke - White Magic LV 4" : 561,
    "Class White Magic - Kluke - White Magic LV 5" : 562,
    "Class White Magic - Kluke - White Magic LV 6" : 563,
    "Class White Magic - Marumaro - Double Item" : 564,
    "Class White Magic - Marumaro - Enhance Item Effect" : 565,
    "Class White Magic - Marumaro - Quick Magic Charge" : 566,
    "Class White Magic - Marumaro - Regenerate HP" : 567,
    "Class White Magic - Marumaro - Resurrection" : 568,
    "Class White Magic - Marumaro - White Magic LV 1" : 569,
    "Class White Magic - Marumaro - White Magic LV 2" : 570,
    "Class White Magic - Marumaro - White Magic LV 3" : 571,
    "Class White Magic - Marumaro - White Magic LV 4" : 572,
    "Class White Magic - Marumaro - White Magic LV 5" : 573,
    "Class White Magic - Marumaro - White Magic LV 6" : 574,
    "Class White Magic - Quick Magic Charge" : 575,
    "Class White Magic - Regenerate HP" : 576,
    "Class White Magic - Resurrection" : 577,
    "Class White Magic - Shu - Double Item" : 578,
    "Class White Magic - Shu - Enhance Item Effect" : 579,
    "Class White Magic - Shu - Quick Magic Charge" : 580,
    "Class White Magic - Shu - Regenerate HP" : 581,
    "Class White Magic - Shu - Resurrection" : 582,
    "Class White Magic - Shu - White Magic LV 1" : 583,
    "Class White Magic - Shu - White Magic LV 2" : 584,
    "Class White Magic - Shu - White Magic LV 3" : 585,
    "Class White Magic - Shu - White Magic LV 4" : 586,
    "Class White Magic - Shu - White Magic LV 5" : 587,
    "Class White Magic - Shu - White Magic LV 6" : 588,
    "Class White Magic - White Magic LV 1" : 589,
    "Class White Magic - White Magic LV 2" : 590,
    "Class White Magic - White Magic LV 3" : 591,
    "Class White Magic - White Magic LV 4" : 592,
    "Class White Magic - White Magic LV 5" : 593,
    "Class White Magic - White Magic LV 6" : 594,
    "Class White Magic - Zola - Double Item" : 595,
    "Class White Magic - Zola - Enhance Item Effect" : 596,
    "Class White Magic - Zola - Quick Magic Charge" : 597,
    "Class White Magic - Zola - Regenerate HP" : 598,
    "Class White Magic - Zola - Resurrection" : 599,
    "Class White Magic - Zola - White Magic LV 1" : 600,
    "Class White Magic - Zola - White Magic LV 2" : 601,
    "Class White Magic - Zola - White Magic LV 3" : 602,
    "Class White Magic - Zola - White Magic LV 4" : 603,
    "Class White Magic - Zola - White Magic LV 5" : 604,
    "Class White Magic - Zola - White Magic LV 6" : 605,
    "Coating Part A" : 606,
    "Coating Part B" : 607,
    "Cookie Recipe" : 608,
    "Copper Bracelet" : 609,
    "Copper Earring" : 610,
    "Copper Necklace" : 611,
    "Creature Compendium" : 612,
    "Cross Trainers" : 613,
    "Crystal Bracelet" : 614,
    "Crystal Earring" : 615,
    "Crystal Ring" : 616,
    "Cure-All" : 617,
    "Death Earring" : 618,
    "Deep Sea Key" : 619,
    "Deodorant" : 620,
    "Devee Elixir" : 621,
    "Devee Idol" : 622,
    "Diamond-Encrusted Ring" : 623,
    "Dog Collar" : 624,
    "Earth Bracelet" : 625,
    "Earth Earring" : 626,
    "Earth Ring" : 627,
    "Elevator Key" : 628,
    "Emerald" : 629,
    "Epistle of the King Ghost" : 630,
    "Eternal Engine Bracelet" : 631,
    "Eternal Engine Necklace" : 632,
    "Eternity Bracelet" : 633,
    "Eternity Earring" : 634,
    "Eternity Necklace" : 635,
    "Eternity Ring" : 636,
    "Eyepatch" : 637,
    "Fire Earring" : 638,
    "Fire Necklace" : 639,
    "Fire Ring" : 640,
    "Fireplace Key" : 641,
    "First-Aid Urn" : 642,
    "Fish-Shaped Key" : 643,
    "Flame Bracelet" : 644,
    "Flawless Amethyst" : 645,
    "Flawless Emerald" : 646,
    "Flawless Ruby" : 647,
    "Flawless Sapphire" : 648,
    "Flip-Flops" : 649,
    "Flower Shard" : 650,
    "Forbidden Crystals" : 651,
    "Fortification Elixir" : 652,
    "Fresh Garlic" : 653,
    "Gabo Leaf" : 654,
    "Gem of Jibral" : 655,
    "Generalist Heart" : 656,
    "Ghost-Crusher Bracelet" : 657,
    "Gold x 100" : 658,
    "Gold x 1000" : 659,
    "Gold x 10000" : 660,
    "Gold x 200" : 661,
    "Gold x 2000" : 662,
    "Gold x 300" : 663,
    "Gold x 3000" : 664,
    "Gold x 500" : 665,
    "Gold x 5000" : 666,
    "Golden Eternal Engine" : 667,
    "Golden Poo" : 668,
    "Gorgo Elixir" : 669,
    "Grand Amethyst" : 670,
    "Grand Emerald" : 671,
    "Grand Light Crystal" : 672,
    "Grand Ruby" : 673,
    "Grand Sapphire" : 674,
    "Grand Shadow Crystal" : 675,
    "Grand Tribes' Earring" : 676,
    "Grand Tribes' Necklace" : 677,
    "Grand Tribes' Ring" : 678,
    "Gravitic Bracelet" : 679,
    "Gravitic Earring" : 680,
    "Gravitic Necklace" : 681,
    "Gravitic Ring" : 682,
    "Guardian Heart" : 683,
    "HP Up Elixir" : 684,
    "Head Doctor's Office Key" : 685,
    "Heatsink Parts" : 686,
    "Hexagonal Crystal" : 687,
    "Himiko's Bracelet" : 688,
    "Himiko's Earring" : 689,
    "Himiko's Necklace" : 690,
    "Himiko's Ring" : 691,
    "Infinity Bracelet" : 692,
    "Infinity Earring" : 693,
    "Infinity Necklace" : 694,
    "Infinity Ring" : 695,
    "Invisibility Elixir" : 696,
    "Iridescent Cyclone" : 697,
    "Iridescent Wind" : 698,
    "Jibral Bracelet" : 699,
    "Jibral Earring" : 700,
    "Jibral Ring" : 701,
    "Kelolon Elixir" : 702,
    "Kelolon Necklace" : 703,
    "Kelolon Powder" : 704,
    "Kerchief" : 705,
    "Key to Layer One" : 706,
    "Key to Layer Three" : 707,
    "Key to Layer Two" : 708,
    "Kimono Sash" : 709,
    "Laser Barrier Parts" : 710,
    "Leather Belt" : 711,
    "Lei" : 712,
    "Life-Crusher Bracelet" : 713,
    "Light Crystal" : 714,
    "Lock-On Upgrade Part A" : 715,
    "Lock-On Upgrade Part B" : 716,
    "Lv 1 - Shine" : 717,
    "Lv 2 - Dizzy" : 718,
    "Lv 2 - Resist" : 719,
    "Lv 3 - Anchor" : 720,
    "Lv 3 - Flara" : 721,
    "Lv 3 - Heala" : 722,
    "Lv 3 - Reflect" : 723,
    "Lv 3 - Winda" : 724,
    "Lv 4 - Cure Paralysis" : 725,
    "Lv 4 - Kelolon" : 726,
    "Lv 4 - Resista" : 727,
    "Lv 4 - Shadowa" : 728,
    "Lv 4 - Shina" : 729,
    "Lv 4 - Trapfloora" : 730,
    "Lv 5 - Erase" : 731,
    "Lv 5 - HP Max Up" : 732,
    "Lv 5 - Healus" : 733,
    "Lv 5 - Paralyze" : 734,
    "Lv 5 - Reflecta" : 735,
    "Lv 5 - Regenera" : 736,
    "Lv 5 - Shellus" : 737,
    "Lv 5 - Shieldus" : 738,
    "Lv 5 - Slowus" : 739,
    "Lv 5 - Waterus" : 740,
    "Lv 5 - Windus" : 741,
    "Lv 6 - Cure-All" : 742,
    "Lv 6 - Curse" : 743,
    "Lv 6 - Extractus" : 744,
    "Lv 6 - Groundus" : 745,
    "Lv 6 - Magic Atk Up" : 746,
    "Lv 6 - Previve" : 747,
    "Lv 6 - Quickus" : 748,
    "Lv 6 - Resistus" : 749,
    "Lv 6 - Trapfloorus" : 750,
    "Lv 6 - Wallus" : 751,
    "Lv 6 - Zephyrus" : 752,
    "MP Boost Elixir" : 753,
    "Magic Crystal Bracelet" : 754,
    "Magic Crystal Earring" : 755,
    "Magic Crystal Necklace" : 756,
    "Magic Crystal Ring" : 757,
    "Magic Elixir" : 758,
    "Magic Life-Crusher Bracelet" : 759,
    "Magic Shoes" : 760,
    "Magical Fortification Elixir" : 761,
    "Magical Medicine" : 762,
    "Medals" : 763,
    "Medals x 10" : 764,
    "Medals x 13" : 765,
    "Medals x 15" : 766,
    "Medals x 2" : 767,
    "Medals x 20" : 768,
    "Medals x 25" : 769,
    "Medals x 3" : 770,
    "Medals x 30" : 771,
    "Medals x 4" : 772,
    "Medals x 40" : 773,
    "Medals x 5" : 774,
    "Medals x 6" : 775,
    "Medals x 7" : 776,
    "Medals x 8" : 777,
    "Medals x 9" : 778,
    "Medicine" : 779,
    "Mega HP Up Elixir" : 780,
    "Mega Invisibility Elixir" : 781,
    "Mega MP Up Elixir" : 782,
    "Mega Magical Medicine" : 783,
    "Mega Medicine" : 784,
    "Mental Surge" : 785,
    "Mirror Bracelet" : 786,
    "Mirror Earring" : 787,
    "Mirror Necklace" : 788,
    "Mirror Ring" : 789,
    "Missile Upgrade Part A" : 790,
    "Missile Upgrade Part B" : 791,
    "Mobility Balm" : 792,
    "Monk Heart" : 793,
    "Moody Dragon's Fang" : 794,
    "Mystery Part Alpha" : 795,
    "Mystery Part Beta" : 796,
    "Mystery Part Deux" : 797,
    "Mystery Part Gamma" : 798,
    "Mystery Part Trois" : 799,
    "Mystery Part Un" : 800,
    "Nene's Bracelet" : 801,
    "Nene's Necklace" : 802,
    "No-Ghost Device" : 803,
    "Ordeal Bracelet" : 804,
    "Ordeal Earring" : 805,
    "Ordeal Ring" : 806,
    "Part of Eternal Engine" : 807,
    "Phantom Dragon's Fang" : 808,
    "Phoenix Talon" : 809,
    "Phoenix Wing" : 810,
    "Poison Powder" : 811,
    "Poo Bracelet" : 812,
    "Power-Swap Dart" : 813,
    "Princess' Kiss" : 814,
    "Prismatic Crystal" : 815,
    "Prismatic Cyclone Bracelet" : 816,
    "Prismatic Wind Bracelet" : 817,
    "Renew Bracelet" : 818,
    "Renew Earring" : 819,
    "Renew Necklace" : 820,
    "Renew Ring" : 821,
    "Repeater Weed" : 822,
    "Ribbon" : 823,
    "Royal's Ring" : 824,
    "Ruby" : 825,
    "Sacred Tree Shard" : 826,
    "Safe Key" : 827,
    "Sahlia's Cookie" : 828,
    "Sapphire" : 829,
    "Scarf" : 830,
    "Shabby Book" : 831,
    "Shadow Crystal" : 832,
    "Shadowstep Shoes" : 833,
    "Shell Badge" : 834,
    "Shell Earring" : 835,
    "Shield Badge" : 836,
    "Shield Earring" : 837,
    "Shoes of Hermes" : 838,
    "Shoes of the Ancients" : 839,
    "Silver Bracelet" : 840,
    "Silver Earring" : 841,
    "Silver Necklace" : 842,
    "Silver Ring" : 843,
    "Sleep Powder" : 844,
    "Spark Dragon's Fang" : 845,
    "Special Gift Card" : 846,
    "Spirit of the Elder Tree" : 847,
    "Steadiness Salve" : 848,
    "Stomach-Band" : 849,
    "Stone Bracelet" : 850,
    "Stone Earring" : 851,
    "Stone Necklace" : 852,
    "Stone Ring" : 853,
    "Stone Shoes" : 854,
    "Stone-Be-Gone" : 855,
    "Stout Garlic" : 856,
    "Sun Necklace" : 857,
    "Supermetal Earring" : 858,
    "Support Magic Heart" : 859,
    "Sword Master Heart" : 860,
    "Tech-Crusher Bracelet" : 861,
    "The Way of the Thief" : 862,
    "Thorn Branch" : 863,
    "Thorn Grass" : 864,
    "Thorn Vines" : 865,
    "Treasure Chest Key" : 866,
    "Ultra Magical Medicine" : 867,
    "Ultra Medicine" : 868,
    "Vitality Elixir" : 869,
    "War-Mage Elixir" : 870,
    "Warp Key" : 871,
    "Warp Point Unlock - Alumaru Village" : 872,
    "Warp Point Unlock - Ancient Factory" : 873,
    "Warp Point Unlock - Ancient Hospital Ruins" : 874,
    "Warp Point Unlock - Ancient Prison - Moat" : 875,
    "Warp Point Unlock - Baroy Town" : 876,
    "Warp Point Unlock - Devour Village" : 877,
    "Warp Point Unlock - Drill Machine" : 878,
    "Warp Point Unlock - Forest Camp" : 879,
    "Warp Point Unlock - Forest of the Dead" : 880,
    "Warp Point Unlock - Gul Mountains" : 881,
    "Warp Point Unlock - Jibral Castle Town" : 882,
    "Warp Point Unlock - Kelaso Village" : 883,
    "Warp Point Unlock - Lago Village" : 884,
    "Warp Point Unlock - Lal Mountains Camp" : 885,
    "Warp Point Unlock - Laser Field" : 886,
    "Warp Point Unlock - Mecha-Robo Cube" : 887,
    "Warp Point Unlock - Mural Town" : 888,
    "Warp Point Unlock - Noluta Village" : 889,
    "Warp Point Unlock - Pachess Town" : 890,
    "Warp Point Unlock - Primitive Cube" : 891,
    "Warp Point Unlock - Primitive Cube - Cauldron Chamber" : 892,
    "Warp Point Unlock - Sea Cube" : 893,
    "Warp Point Unlock - Talta Village" : 894,
    "Water Bracelet" : 895,
    "Water Earring" : 896,
    "Water Necklace" : 897,
    "Water Ring" : 898,
    "Weapon Parts" : 899,
    "White Magic Heart" : 900,
    "Wind Bracelet" : 901,
    "Wind Necklace" : 902,
    "Wind Ring" : 903,
    "Zephyr Chocolate" : 904,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Stone Necklace" : ItemClassification.useful,
    "Stone Bracelet" : ItemClassification.useful,
    "Medicine" : ItemClassification.useful,
    "Light Crystal" : ItemClassification.useful,
    "Phoenix Talon" : ItemClassification.useful,
    "Bellybutton Ring of Fire" : ItemClassification.useful,
    "Creature Compendium" : ItemClassification.useful,
    "Gold x 300" : ItemClassification.useful,
    "Stone Earring" : ItemClassification.useful,
    "Antidote" : ItemClassification.useful,
    "Cross Trainers" : ItemClassification.useful,
    "Deodorant" : ItemClassification.useful,
    "Thorn Grass" : ItemClassification.useful,
    "Stone Ring" : ItemClassification.useful,
    "Emerald" : ItemClassification.useful,
    "Fresh Garlic" : ItemClassification.useful,
    "Magical Medicine" : ItemClassification.useful,
    "Gold x 200" : ItemClassification.useful,
    "Amethyst" : ItemClassification.useful,
    "Copper Bracelet" : ItemClassification.useful,
    "Gold x 500" : ItemClassification.useful,
    "Copper Earring" : ItemClassification.useful,
    "Bellybutton Ring of Water" : ItemClassification.useful,
    "Stout Garlic" : ItemClassification.useful,
    "Thorn Vines" : ItemClassification.useful,
    "No-Ghost Device" : ItemClassification.useful,
    "Medals" : ItemClassification.useful,
    "Sapphire" : ItemClassification.useful,
    "Medals x 5" : ItemClassification.useful,
    "Ruby" : ItemClassification.useful,
    "Medals x 3" : ItemClassification.useful,
    "Mega Medicine" : ItemClassification.useful,
    "Medals x 2" : ItemClassification.useful,
    "HP Up Elixir" : ItemClassification.useful,
    "Invisibility Elixir" : ItemClassification.useful,
    "Lv 1 - Shine" : ItemClassification.useful,
    "Mega Magical Medicine" : ItemClassification.useful,
    "Lv 5 - Slowus" : ItemClassification.useful,
    "Mobility Balm" : ItemClassification.useful,
    "Lv 6 - Trapfloorus" : ItemClassification.useful,
    "Ancient Warrior's Earring" : ItemClassification.useful,
    "Head Doctor's Office Key" : ItemClassification.useful,
    "Ultra Medicine" : ItemClassification.useful,
    "Silver Ring" : ItemClassification.useful,
    "Silver Bracelet" : ItemClassification.useful,
    "Magic Crystal Ring" : ItemClassification.useful,
    "Safe Key" : ItemClassification.useful,
    "Vitality Elixir" : ItemClassification.useful,
    "Mega HP Up Elixir" : ItemClassification.useful,
    "Black Magic Heart" : ItemClassification.useful,
    "White Magic Heart" : ItemClassification.useful,
    "Silver Necklace" : ItemClassification.useful,
    "Magic Crystal Necklace" : ItemClassification.useful,
    "Shadow Crystal" : ItemClassification.useful,
    "Lv 5 - Shellus" : ItemClassification.useful,
    "Kelolon Powder" : ItemClassification.useful,
    "Treasure Chest Key" : ItemClassification.useful,
    "MP Boost Elixir" : ItemClassification.useful,
    "Poison Powder" : ItemClassification.useful,
    "Silver Earring" : ItemClassification.useful,
    "Medals x 7" : ItemClassification.useful,
    "Magic Crystal Bracelet" : ItemClassification.useful,
    "Medals x 6" : ItemClassification.useful,
    "Mega MP Up Elixir" : ItemClassification.useful,
    "Mental Surge" : ItemClassification.useful,
    "Hexagonal Crystal" : ItemClassification.useful,
    "Lv 3 - Flara" : ItemClassification.useful,
    "Cure-All" : ItemClassification.useful,
    "Water Necklace" : ItemClassification.useful,
    "Prismatic Crystal" : ItemClassification.useful,
    "Iridescent Wind" : ItemClassification.useful,
    "Flip-Flops" : ItemClassification.useful,
    "Generalist Heart" : ItemClassification.useful,
    "Water Earring" : ItemClassification.useful,
    "Fish-Shaped Key" : ItemClassification.useful,
    "Earth Ring" : ItemClassification.useful,
    "Grand Sapphire" : ItemClassification.useful,
    "Thorn Branch" : ItemClassification.useful,
    "Iridescent Cyclone" : ItemClassification.useful,
    "Grand Emerald" : ItemClassification.useful,
    "Earth Bracelet" : ItemClassification.useful,
    "Death Earring" : ItemClassification.useful,
    "Spirit of the Elder Tree" : ItemClassification.useful,
    "Steadiness Salve" : ItemClassification.useful,
    "Phoenix Wing" : ItemClassification.useful,
    "Water Ring" : ItemClassification.useful,
    "Princess' Kiss" : ItemClassification.useful,
    "Lv 4 - Shina" : ItemClassification.useful,
    "Mega Invisibility Elixir" : ItemClassification.useful,
    "Grand Ruby" : ItemClassification.useful,
    "Magic Elixir" : ItemClassification.useful,
    "Gold x 1000" : ItemClassification.useful,
    "Gabo Leaf" : ItemClassification.useful,
    "Wind Bracelet" : ItemClassification.useful,
    "Lv 2 - Dizzy" : ItemClassification.useful,
    "Lv 2 - Resist" : ItemClassification.useful,
    "Lv 5 - Windus" : ItemClassification.useful,
    "Chain" : ItemClassification.useful,
    "Medals x 40" : ItemClassification.useful,
    "Medals x 9" : ItemClassification.useful,
    "Earth Earring" : ItemClassification.useful,
    "Gold x 2000" : ItemClassification.useful,
    "Flawless Amethyst" : ItemClassification.useful,
    "Ancient Fossil" : ItemClassification.useful,
    "Power-Swap Dart" : ItemClassification.useful,
    "Spark Dragon's Fang" : ItemClassification.useful,
    "Flawless Ruby" : ItemClassification.useful,
    "Ancient Feather" : ItemClassification.useful,
    "Lv 4 - Cure Paralysis" : ItemClassification.useful,
    "Medals x 8" : ItemClassification.useful,
    "Fire Earring" : ItemClassification.useful,
    "Medals x 4" : ItemClassification.useful,
    "Gorgo Elixir" : ItemClassification.useful,
    "Flawless Sapphire" : ItemClassification.useful,
    "Repeater Weed" : ItemClassification.useful,
    "Water Bracelet" : ItemClassification.useful,
    "Jibral Ring" : ItemClassification.useful,
    "Grand Shadow Crystal" : ItemClassification.useful,
    "Flawless Emerald" : ItemClassification.useful,
    "Shabby Book" : ItemClassification.useful,
    "Wind Necklace" : ItemClassification.useful,
    "Jibral Earring" : ItemClassification.useful,
    "Grand Light Crystal" : ItemClassification.useful,
    "Ultra Magical Medicine" : ItemClassification.useful,
    "Sleep Powder" : ItemClassification.useful,
    "Broken Eternal Engine" : ItemClassification.useful,
    "Lv 4 - Trapfloora" : ItemClassification.useful,
    "Lv 4 - Shadowa" : ItemClassification.useful,
    "Elevator Key" : ItemClassification.useful,
    "Jibral Bracelet" : ItemClassification.useful,
    "The Way of the Thief" : ItemClassification.useful,
    "Supermetal Earring" : ItemClassification.useful,
    "Grand Amethyst" : ItemClassification.useful,
    "Dog Collar" : ItemClassification.useful,
    "Devee Elixir" : ItemClassification.useful,
    "Grand Tribes' Ring" : ItemClassification.useful,
    "Part of Eternal Engine" : ItemClassification.useful,
    "Grand Tribes' Earring" : ItemClassification.useful,
    "Shoes of the Ancients" : ItemClassification.useful,
    "Bellybutton Ring of Wind" : ItemClassification.useful,
    "Stone Shoes" : ItemClassification.useful,
    "Ancient Sorcerer's Necklace" : ItemClassification.useful,
    "Ancient Warrior's Necklace" : ItemClassification.useful,
    "Moody Dragon's Fang" : ItemClassification.useful,
    "Crystal Ring" : ItemClassification.useful,
    "Renew Earring" : ItemClassification.useful,
    "Shoes of Hermes" : ItemClassification.useful,
    "Ballet Shoes" : ItemClassification.useful,
    "Lv 5 - Shieldus" : ItemClassification.useful,
    "Ancient Warrior's Bracelet" : ItemClassification.useful,
    "Leather Belt" : ItemClassification.useful,
    "Mystery Part Beta" : ItemClassification.useful,
    "Medals x 15" : ItemClassification.useful,
    "Golden Eternal Engine" : ItemClassification.useful,
    "Bow Tie" : ItemClassification.useful,
    "Kerchief" : ItemClassification.useful,
    "Crystal Bracelet" : ItemClassification.useful,
    "Belt of Hermes" : ItemClassification.useful,
    "Ancient Warrior's Ring" : ItemClassification.useful,
    "Champion's Belt" : ItemClassification.useful,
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
    "Black Belt" : ItemClassification.useful,
    "Shadowstep Shoes" : ItemClassification.useful,
    "Gold x 10000" : ItemClassification.useful,
    "Weapon Parts" : ItemClassification.useful,
    "Key to Layer One" : ItemClassification.useful,
    "Tech-Crusher Bracelet" : ItemClassification.useful,
    "Key to Layer Two" : ItemClassification.useful,
    "Renew Bracelet" : ItemClassification.useful,
    "Key to Layer Three" : ItemClassification.useful,
    "Mystery Part Deux" : ItemClassification.useful,
    "Infinity Earring" : ItemClassification.useful,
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
    "Kelolon Necklace" : ItemClassification.useful,
    "Monk Heart" : ItemClassification.useful,
    "Prismatic Wind Bracelet" : ItemClassification.useful,
    "Himiko's Earring" : ItemClassification.useful,
    "Barrier Magic Heart" : ItemClassification.useful,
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
    "Bellybutton Ring of Earth" : ItemClassification.useful,
    "Mystery Part Un" : ItemClassification.useful,
    "Gold x 5000" : ItemClassification.useful,
    "Diamond-Encrusted Ring" : ItemClassification.useful,
    "Golden Poo" : ItemClassification.useful,
    "Autograph Paper" : ItemClassification.useful,
    "Fire Ring" : ItemClassification.useful,
    "Lv 3 - Heala" : ItemClassification.useful,
    "Ancient Phonograph" : ItemClassification.useful,
    "Ordeal Earring" : ItemClassification.useful,
    "Lv 3 - Winda" : ItemClassification.useful,
    "Grand Tribes' Necklace" : ItemClassification.useful,
    "Medals x 20" : ItemClassification.useful,
    "Body Builder's Elixir" : ItemClassification.useful,
    "Banana" : ItemClassification.useful,
    "First-Aid Urn" : ItemClassification.useful,
    "War-Mage Elixir" : ItemClassification.useful,
    "Royal's Ring" : ItemClassification.useful,
    "Magic Shoes" : ItemClassification.useful,
    "Shield Earring" : ItemClassification.useful,
    "Lv 4 - Resista" : ItemClassification.useful,
    "Gold x 3000" : ItemClassification.useful,
    "Shell Earring" : ItemClassification.useful,
    "Shell Badge" : ItemClassification.useful,
    "Gold x 100" : ItemClassification.useful,
    "Magical Fortification Elixir" : ItemClassification.useful,
    "Medals x 10" : ItemClassification.useful,
    "Kelolon Elixir" : ItemClassification.useful,
    "Fireplace Key" : ItemClassification.useful,
    "Ordeal Ring" : ItemClassification.useful,
    "Flame Bracelet" : ItemClassification.useful,
    "Devee Idol" : ItemClassification.useful,
    "Acorn Shoes" : ItemClassification.useful,
    "Eternal Engine Bracelet" : ItemClassification.useful,
    "Kimono Sash" : ItemClassification.useful,
    "Lv 3 - Reflect" : ItemClassification.useful,
    "Mystery Part Alpha" : ItemClassification.useful,
    "Lv 3 - Anchor" : ItemClassification.useful,
    "Gravitic Ring" : ItemClassification.useful,
    "Eternity Earring" : ItemClassification.useful,
    "Lv 4 - Kelolon" : ItemClassification.useful,
    "Zephyr Chocolate" : ItemClassification.useful,
    "Poo Bracelet" : ItemClassification.useful,
    "Lv 6 - Groundus" : ItemClassification.useful,
    "Lv 5 - Waterus" : ItemClassification.useful,
    "Medals x 25" : ItemClassification.useful,
    "Alacrity Elixir" : ItemClassification.useful,
    "Mirror Earring" : ItemClassification.useful,
    "Scarf" : ItemClassification.useful,
    "Gem of Jibral" : ItemClassification.useful,
    "Lv 6 - Quickus" : ItemClassification.useful,
    "Lv 6 - Zephyrus" : ItemClassification.useful,
    "Sahlia's Cookie" : ItemClassification.useful,
    "Cookie Recipe" : ItemClassification.useful,
    "Eternal Engine Necklace" : ItemClassification.useful,
    "Coating Part B" : ItemClassification.useful,
    "Ghost-Crusher Bracelet" : ItemClassification.useful,
    "Aurora Droplet" : ItemClassification.useful,
    "Fortification Elixir" : ItemClassification.useful,
    "Eyepatch" : ItemClassification.useful,
    "Forbidden Crystals" : ItemClassification.useful,
    "Missile Upgrade Part B" : ItemClassification.useful,
    "Mirror Bracelet" : ItemClassification.useful,
    "Special Gift Card" : ItemClassification.useful,
    "Ordeal Bracelet" : ItemClassification.useful,
    "Amethyst Dragon's Fang" : ItemClassification.useful,
    "Heatsink Parts" : ItemClassification.useful,
    "Medals x 30" : ItemClassification.useful,
    "Fire Necklace" : ItemClassification.useful,
    "Blizzard Dragon's Fang" : ItemClassification.useful,
    "Wind Ring" : ItemClassification.useful,
    "Medals x 13" : ItemClassification.useful,
    "Sun Necklace" : ItemClassification.useful,
    "Mystery Part Trois" : ItemClassification.useful,
    "Magic Crystal Earring" : ItemClassification.useful,
    "Stone-Be-Gone" : ItemClassification.useful,
    "Copper Necklace" : ItemClassification.useful,
    "Phantom Dragon's Fang" : ItemClassification.useful,
    "Autographed Manuscript" : ItemClassification.useful,
    "Warp Point Unlock - Drill Machine" : ItemClassification.progression,
    "Warp Point Unlock - Ancient Hospital Ruins" : ItemClassification.progression,
    "Warp Point Unlock - Lago Village" : ItemClassification.progression,
    "Warp Point Unlock - Forest Camp" : ItemClassification.progression,
    "Warp Point Unlock - Forest of the Dead" : ItemClassification.progression,
    "Warp Point Unlock - Gul Mountains" : ItemClassification.progression,
    "Warp Point Unlock - Talta Village" : ItemClassification.progression,
    "Warp Point Unlock - Mural Town" : ItemClassification.progression,
    "Warp Point Unlock - Jibral Castle Town" : ItemClassification.progression,
    "Warp Point Unlock - Alumaru Village" : ItemClassification.progression,
    "Warp Point Unlock - Laser Field" : ItemClassification.progression,
    "Warp Point Unlock - Baroy Town" : ItemClassification.progression,
    "Warp Point Unlock - Ancient Factory" : ItemClassification.progression,
    "Warp Point Unlock - Ancient Prison - Moat" : ItemClassification.progression,
    "Warp Point Unlock - Pachess Town" : ItemClassification.progression,
    "Warp Point Unlock - Devour Village" : ItemClassification.progression,
    "Warp Point Unlock - Noluta Village" : ItemClassification.progression,
    "Warp Point Unlock - Lal Mountains Camp" : ItemClassification.progression,
    "Warp Point Unlock - Kelaso Village" : ItemClassification.progression,
    "Warp Point Unlock - Sea Cube" : ItemClassification.progression,
    "Warp Point Unlock - Mecha-Robo Cube" : ItemClassification.progression,
    "Warp Point Unlock - Primitive Cube" : ItemClassification.progression,
    "Warp Point Unlock - Primitive Cube - Cauldron Chamber" : ItemClassification.progression,
    "Warp Key" : ItemClassification.progression,
    "Class White Magic - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Double Item" : ItemClassification.progression,
    "Class White Magic - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Resurrection" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Double-Cast" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Field Barrier 3" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 6" : ItemClassification.progression,
    "Class Monk - Attract Aura" : ItemClassification.progression,
    "Class Monk - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Meditation" : ItemClassification.progression,
    "Class Monk - Charged Attack" : ItemClassification.progression,
    "Class Monk - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Battle Essence" : ItemClassification.progression,
    "Class Monk - Repel Aura" : ItemClassification.progression,
    "Class Monk - Attack Amp" : ItemClassification.progression,
    "Class Monk - Less Is More" : ItemClassification.progression,
    "Class Monk - Absolute Counterattack" : ItemClassification.progression,
    "Class Guardian - Guard" : ItemClassification.progression,
    "Class Guardian - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Caution" : ItemClassification.progression,
    "Class Guardian - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Vigilance" : ItemClassification.progression,
    "Class Guardian - Endure" : ItemClassification.progression,
    "Class Guardian - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Total Guard" : ItemClassification.progression,
    "Class Guardian - Berserker" : ItemClassification.progression,
    "Class Assassin - Steal" : ItemClassification.progression,
    "Class Assassin - Security" : ItemClassification.progression,
    "Class Assassin - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Negotiate" : ItemClassification.progression,
    "Class Assassin - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Stealth" : ItemClassification.progression,
    "Class Assassin - Surprise" : ItemClassification.progression,
    "Class Assassin - Loot" : ItemClassification.progression,
    "Class Assassin - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Control" : ItemClassification.progression,
    "Class Assassin - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Double Strike" : ItemClassification.progression,
    "Class Generalist - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Skill +2" : ItemClassification.progression,
    "Class Generalist - Skill +3" : ItemClassification.progression,
    "Class Generalist - Skill +4" : ItemClassification.progression,
    "Class Generalist - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Skill +5" : ItemClassification.progression,
    "Class Generalist - Skill +6" : ItemClassification.progression,
    "Class Generalist - Skill +7" : ItemClassification.progression,
    "Class Generalist - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Skill +8" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Shu - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Shu - Double Item" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Shu - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Shu - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Shu - Resurrection" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Jiro - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Jiro - Double Item" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Jiro - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Jiro - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Jiro - Resurrection" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Kluke - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Kluke - Double Item" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Kluke - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Kluke - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Kluke - Resurrection" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Marumaro - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Marumaro - Double Item" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Marumaro - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Marumaro - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Marumaro - Resurrection" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Zola - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Zola - Double Item" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Zola - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Zola - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Zola - Resurrection" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Shu - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Shu - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Shu - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Jiro - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Jiro - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Jiro - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Kluke - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Kluke - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Kluke - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Zola - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Zola - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Zola - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Shu - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Shu - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Shu - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Jiro - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Jiro - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Jiro - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Kluke - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Kluke - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Kluke - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Zola - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Zola - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Zola - Double-Cast" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Field Barrier 3" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Shu - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Shu - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Shu - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Shu - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Shu - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Jiro - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Jiro - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Jiro - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Jiro - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Jiro - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Kluke - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Kluke - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Kluke - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Kluke - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Kluke - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Zola - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Zola - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Zola - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Zola - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Zola - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 6" : ItemClassification.progression,
    "Class Monk - Shu - Attract Aura" : ItemClassification.progression,
    "Class Monk - Shu - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Shu - Meditation" : ItemClassification.progression,
    "Class Monk - Shu - Charged Attack" : ItemClassification.progression,
    "Class Monk - Shu - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Shu - Battle Essence" : ItemClassification.progression,
    "Class Monk - Shu - Repel Aura" : ItemClassification.progression,
    "Class Monk - Shu - Attack Amp" : ItemClassification.progression,
    "Class Monk - Shu - Less Is More" : ItemClassification.progression,
    "Class Monk - Shu - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Jiro - Attract Aura" : ItemClassification.progression,
    "Class Monk - Jiro - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Jiro - Meditation" : ItemClassification.progression,
    "Class Monk - Jiro - Charged Attack" : ItemClassification.progression,
    "Class Monk - Jiro - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Jiro - Battle Essence" : ItemClassification.progression,
    "Class Monk - Jiro - Repel Aura" : ItemClassification.progression,
    "Class Monk - Jiro - Attack Amp" : ItemClassification.progression,
    "Class Monk - Jiro - Less Is More" : ItemClassification.progression,
    "Class Monk - Jiro - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Kluke - Attract Aura" : ItemClassification.progression,
    "Class Monk - Kluke - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Kluke - Meditation" : ItemClassification.progression,
    "Class Monk - Kluke - Charged Attack" : ItemClassification.progression,
    "Class Monk - Kluke - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Kluke - Battle Essence" : ItemClassification.progression,
    "Class Monk - Kluke - Repel Aura" : ItemClassification.progression,
    "Class Monk - Kluke - Attack Amp" : ItemClassification.progression,
    "Class Monk - Kluke - Less Is More" : ItemClassification.progression,
    "Class Monk - Kluke - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Marumaro - Attract Aura" : ItemClassification.progression,
    "Class Monk - Marumaro - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Marumaro - Meditation" : ItemClassification.progression,
    "Class Monk - Marumaro - Charged Attack" : ItemClassification.progression,
    "Class Monk - Marumaro - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Marumaro - Battle Essence" : ItemClassification.progression,
    "Class Monk - Marumaro - Repel Aura" : ItemClassification.progression,
    "Class Monk - Marumaro - Attack Amp" : ItemClassification.progression,
    "Class Monk - Marumaro - Less Is More" : ItemClassification.progression,
    "Class Monk - Marumaro - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Zola - Attract Aura" : ItemClassification.progression,
    "Class Monk - Zola - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Zola - Meditation" : ItemClassification.progression,
    "Class Monk - Zola - Charged Attack" : ItemClassification.progression,
    "Class Monk - Zola - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Zola - Battle Essence" : ItemClassification.progression,
    "Class Monk - Zola - Repel Aura" : ItemClassification.progression,
    "Class Monk - Zola - Attack Amp" : ItemClassification.progression,
    "Class Monk - Zola - Less Is More" : ItemClassification.progression,
    "Class Monk - Zola - Absolute Counterattack" : ItemClassification.progression,
    "Class Guardian - Shu - Guard" : ItemClassification.progression,
    "Class Guardian - Shu - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Shu - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Shu - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Shu - Caution" : ItemClassification.progression,
    "Class Guardian - Shu - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Shu - Vigilance" : ItemClassification.progression,
    "Class Guardian - Shu - Endure" : ItemClassification.progression,
    "Class Guardian - Shu - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Shu - Total Guard" : ItemClassification.progression,
    "Class Guardian - Shu - Berserker" : ItemClassification.progression,
    "Class Guardian - Jiro - Guard" : ItemClassification.progression,
    "Class Guardian - Jiro - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Jiro - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Jiro - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Jiro - Caution" : ItemClassification.progression,
    "Class Guardian - Jiro - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Jiro - Vigilance" : ItemClassification.progression,
    "Class Guardian - Jiro - Endure" : ItemClassification.progression,
    "Class Guardian - Jiro - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Jiro - Total Guard" : ItemClassification.progression,
    "Class Guardian - Jiro - Berserker" : ItemClassification.progression,
    "Class Guardian - Kluke - Guard" : ItemClassification.progression,
    "Class Guardian - Kluke - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Kluke - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Kluke - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Kluke - Caution" : ItemClassification.progression,
    "Class Guardian - Kluke - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Kluke - Vigilance" : ItemClassification.progression,
    "Class Guardian - Kluke - Endure" : ItemClassification.progression,
    "Class Guardian - Kluke - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Kluke - Total Guard" : ItemClassification.progression,
    "Class Guardian - Kluke - Berserker" : ItemClassification.progression,
    "Class Guardian - Marumaro - Guard" : ItemClassification.progression,
    "Class Guardian - Marumaro - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Marumaro - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Marumaro - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Marumaro - Caution" : ItemClassification.progression,
    "Class Guardian - Marumaro - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Marumaro - Vigilance" : ItemClassification.progression,
    "Class Guardian - Marumaro - Endure" : ItemClassification.progression,
    "Class Guardian - Marumaro - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Marumaro - Total Guard" : ItemClassification.progression,
    "Class Guardian - Marumaro - Berserker" : ItemClassification.progression,
    "Class Guardian - Zola - Guard" : ItemClassification.progression,
    "Class Guardian - Zola - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Zola - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Zola - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Zola - Caution" : ItemClassification.progression,
    "Class Guardian - Zola - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Zola - Vigilance" : ItemClassification.progression,
    "Class Guardian - Zola - Endure" : ItemClassification.progression,
    "Class Guardian - Zola - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Zola - Total Guard" : ItemClassification.progression,
    "Class Guardian - Zola - Berserker" : ItemClassification.progression,
    "Class Assassin - Shu - Steal" : ItemClassification.progression,
    "Class Assassin - Shu - Security" : ItemClassification.progression,
    "Class Assassin - Shu - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Shu - Negotiate" : ItemClassification.progression,
    "Class Assassin - Shu - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Shu - Stealth" : ItemClassification.progression,
    "Class Assassin - Shu - Surprise" : ItemClassification.progression,
    "Class Assassin - Shu - Loot" : ItemClassification.progression,
    "Class Assassin - Shu - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Shu - Control" : ItemClassification.progression,
    "Class Assassin - Shu - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Shu - Double Strike" : ItemClassification.progression,
    "Class Assassin - Jiro - Steal" : ItemClassification.progression,
    "Class Assassin - Jiro - Security" : ItemClassification.progression,
    "Class Assassin - Jiro - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Jiro - Negotiate" : ItemClassification.progression,
    "Class Assassin - Jiro - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Jiro - Stealth" : ItemClassification.progression,
    "Class Assassin - Jiro - Surprise" : ItemClassification.progression,
    "Class Assassin - Jiro - Loot" : ItemClassification.progression,
    "Class Assassin - Jiro - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Jiro - Control" : ItemClassification.progression,
    "Class Assassin - Jiro - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Jiro - Double Strike" : ItemClassification.progression,
    "Class Assassin - Kluke - Steal" : ItemClassification.progression,
    "Class Assassin - Kluke - Security" : ItemClassification.progression,
    "Class Assassin - Kluke - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Kluke - Negotiate" : ItemClassification.progression,
    "Class Assassin - Kluke - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Kluke - Stealth" : ItemClassification.progression,
    "Class Assassin - Kluke - Surprise" : ItemClassification.progression,
    "Class Assassin - Kluke - Loot" : ItemClassification.progression,
    "Class Assassin - Kluke - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Kluke - Control" : ItemClassification.progression,
    "Class Assassin - Kluke - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Kluke - Double Strike" : ItemClassification.progression,
    "Class Assassin - Marumaro - Steal" : ItemClassification.progression,
    "Class Assassin - Marumaro - Security" : ItemClassification.progression,
    "Class Assassin - Marumaro - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Marumaro - Negotiate" : ItemClassification.progression,
    "Class Assassin - Marumaro - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Marumaro - Stealth" : ItemClassification.progression,
    "Class Assassin - Marumaro - Surprise" : ItemClassification.progression,
    "Class Assassin - Marumaro - Loot" : ItemClassification.progression,
    "Class Assassin - Marumaro - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Marumaro - Control" : ItemClassification.progression,
    "Class Assassin - Marumaro - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Marumaro - Double Strike" : ItemClassification.progression,
    "Class Assassin - Zola - Steal" : ItemClassification.progression,
    "Class Assassin - Zola - Security" : ItemClassification.progression,
    "Class Assassin - Zola - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Zola - Negotiate" : ItemClassification.progression,
    "Class Assassin - Zola - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Zola - Stealth" : ItemClassification.progression,
    "Class Assassin - Zola - Surprise" : ItemClassification.progression,
    "Class Assassin - Zola - Loot" : ItemClassification.progression,
    "Class Assassin - Zola - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Zola - Control" : ItemClassification.progression,
    "Class Assassin - Zola - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Zola - Double Strike" : ItemClassification.progression,
    "Class Generalist - Shu - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +2" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +3" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +4" : ItemClassification.progression,
    "Class Generalist - Shu - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +5" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +6" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +7" : ItemClassification.progression,
    "Class Generalist - Shu - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +8" : ItemClassification.progression,
    "Class Generalist - Jiro - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +2" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +3" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +4" : ItemClassification.progression,
    "Class Generalist - Jiro - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +5" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +6" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +7" : ItemClassification.progression,
    "Class Generalist - Jiro - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +8" : ItemClassification.progression,
    "Class Generalist - Kluke - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +2" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +3" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +4" : ItemClassification.progression,
    "Class Generalist - Kluke - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +5" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +6" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +7" : ItemClassification.progression,
    "Class Generalist - Kluke - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +8" : ItemClassification.progression,
    "Class Generalist - Marumaro - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +2" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +3" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +4" : ItemClassification.progression,
    "Class Generalist - Marumaro - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +5" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +6" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +7" : ItemClassification.progression,
    "Class Generalist - Marumaro - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +8" : ItemClassification.progression,
    "Class Generalist - Zola - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +2" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +3" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +4" : ItemClassification.progression,
    "Class Generalist - Zola - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +5" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +6" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +7" : ItemClassification.progression,
    "Class Generalist - Zola - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +8" : ItemClassification.progression,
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

    # Generated Items

    if world.options.chestsanity == "true":
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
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
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Bellybutton Ring of Fire"))
        itempool.append(world.create_item("Bellybutton Ring of Fire"))
        itempool.append(world.create_item("Creature Compendium"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Stone Earring"))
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
        itempool.append(world.create_item("Cross Trainers"))
        itempool.append(world.create_item("Cross Trainers"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Stone Ring"))
        itempool.append(world.create_item("Stone Ring"))
        itempool.append(world.create_item("Emerald"))
        itempool.append(world.create_item("Emerald"))
        itempool.append(world.create_item("Fresh Garlic"))
        itempool.append(world.create_item("Fresh Garlic"))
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
        itempool.append(world.create_item("Gold x 200"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Copper Bracelet"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Copper Earring"))
        itempool.append(world.create_item("Bellybutton Ring of Water"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("No-Ghost Device"))
        itempool.append(world.create_item("No-Ghost Device"))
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
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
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
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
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
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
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
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Lv 1 - Shine"))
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
        itempool.append(world.create_item("Lv 5 - Slowus"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Lv 6 - Trapfloorus"))
        itempool.append(world.create_item("Ancient Warrior's Earring"))
        itempool.append(world.create_item("Ancient Warrior's Earring"))
        itempool.append(world.create_item("Head Doctor's Office Key"))
        itempool.append(world.create_item("Head Doctor's Office Key"))
        itempool.append(world.create_item("Head Doctor's Office Key"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Silver Ring"))
        itempool.append(world.create_item("Silver Bracelet"))
        itempool.append(world.create_item("Magic Crystal Ring"))
        itempool.append(world.create_item("Safe Key"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("White Magic Heart"))
        itempool.append(world.create_item("White Magic Heart"))
        itempool.append(world.create_item("Silver Necklace"))
        itempool.append(world.create_item("Magic Crystal Necklace"))
        itempool.append(world.create_item("Magic Crystal Necklace"))
        itempool.append(world.create_item("Magic Crystal Necklace"))
        itempool.append(world.create_item("Magic Crystal Necklace"))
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
        itempool.append(world.create_item("Lv 5 - Shellus"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Treasure Chest Key"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Silver Earring"))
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
        itempool.append(world.create_item("Magic Crystal Bracelet"))
        itempool.append(world.create_item("Medals x 6"))
        itempool.append(world.create_item("Medals x 6"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Hexagonal Crystal"))
        itempool.append(world.create_item("Lv 3 - Flara"))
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
        itempool.append(world.create_item("Water Necklace"))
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
        itempool.append(world.create_item("Flip-Flops"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Water Earring"))
        itempool.append(world.create_item("Water Earring"))
        itempool.append(world.create_item("Fish-Shaped Key"))
        itempool.append(world.create_item("Earth Ring"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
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
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Earth Bracelet"))
        itempool.append(world.create_item("Death Earring"))
        itempool.append(world.create_item("Spirit of the Elder Tree"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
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
        itempool.append(world.create_item("Water Ring"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Lv 4 - Shina"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Wind Bracelet"))
        itempool.append(world.create_item("Lv 2 - Dizzy"))
        itempool.append(world.create_item("Lv 2 - Resist"))
        itempool.append(world.create_item("Lv 5 - Windus"))
        itempool.append(world.create_item("Chain"))
        itempool.append(world.create_item("Chain"))
        itempool.append(world.create_item("Medals x 40"))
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
        itempool.append(world.create_item("Earth Earring"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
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
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Spark Dragon's Fang"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Lv 4 - Cure Paralysis"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Fire Earring"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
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
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Water Bracelet"))
        itempool.append(world.create_item("Jibral Ring"))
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
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Shabby Book"))
        itempool.append(world.create_item("Wind Necklace"))
        itempool.append(world.create_item("Jibral Earring"))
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
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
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
        itempool.append(world.create_item("Lv 4 - Trapfloora"))
        itempool.append(world.create_item("Lv 4 - Shadowa"))
        itempool.append(world.create_item("Elevator Key"))
        itempool.append(world.create_item("Jibral Bracelet"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("Supermetal Earring"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Grand Tribes' Ring"))
        itempool.append(world.create_item("Grand Tribes' Ring"))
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
        itempool.append(world.create_item("Grand Tribes' Earring"))
        itempool.append(world.create_item("Grand Tribes' Earring"))
        itempool.append(world.create_item("Shoes of the Ancients"))
        itempool.append(world.create_item("Bellybutton Ring of Wind"))
        itempool.append(world.create_item("Stone Shoes"))
        itempool.append(world.create_item("Stone Shoes"))
        itempool.append(world.create_item("Ancient Sorcerer's Necklace"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Moody Dragon's Fang"))
        itempool.append(world.create_item("Crystal Ring"))
        itempool.append(world.create_item("Crystal Ring"))
        itempool.append(world.create_item("Renew Earring"))
        itempool.append(world.create_item("Shoes of Hermes"))
        itempool.append(world.create_item("Ballet Shoes"))
        itempool.append(world.create_item("Ballet Shoes"))
        itempool.append(world.create_item("Lv 5 - Shieldus"))
        itempool.append(world.create_item("Ancient Warrior's Bracelet"))
        itempool.append(world.create_item("Ancient Warrior's Bracelet"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Mystery Part Beta"))
        itempool.append(world.create_item("Medals x 15"))
        itempool.append(world.create_item("Golden Eternal Engine"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Kerchief"))
        itempool.append(world.create_item("Crystal Bracelet"))
        itempool.append(world.create_item("Crystal Bracelet"))
        itempool.append(world.create_item("Belt of Hermes"))
        itempool.append(world.create_item("Belt of Hermes"))
        itempool.append(world.create_item("Ancient Warrior's Ring"))
        itempool.append(world.create_item("Ancient Warrior's Ring"))
        itempool.append(world.create_item("Champion's Belt"))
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
        itempool.append(world.create_item("Black Belt"))
        itempool.append(world.create_item("Black Belt"))
        itempool.append(world.create_item("Shadowstep Shoes"))
        itempool.append(world.create_item("Gold x 10000"))
        itempool.append(world.create_item("Weapon Parts"))
        itempool.append(world.create_item("Key to Layer One"))
        itempool.append(world.create_item("Tech-Crusher Bracelet"))
        itempool.append(world.create_item("Key to Layer Two"))
        itempool.append(world.create_item("Renew Bracelet"))
        itempool.append(world.create_item("Key to Layer Three"))
        itempool.append(world.create_item("Mystery Part Deux"))
        itempool.append(world.create_item("Infinity Earring"))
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
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Monk Heart"))
        itempool.append(world.create_item("Monk Heart"))
        itempool.append(world.create_item("Prismatic Wind Bracelet"))
        itempool.append(world.create_item("Himiko's Earring"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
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
        itempool.append(world.create_item("Bellybutton Ring of Earth"))
        itempool.append(world.create_item("Mystery Part Un"))
        itempool.append(world.create_item("Gold x 5000"))
        itempool.append(world.create_item("Diamond-Encrusted Ring"))
        itempool.append(world.create_item("Golden Poo"))
        itempool.append(world.create_item("Golden Poo"))
        itempool.append(world.create_item("Autograph Paper"))
        itempool.append(world.create_item("Fire Ring"))
        itempool.append(world.create_item("Fire Ring"))
        itempool.append(world.create_item("Lv 3 - Heala"))
        itempool.append(world.create_item("Lv 3 - Heala"))
        itempool.append(world.create_item("Ancient Phonograph"))
        itempool.append(world.create_item("Ancient Phonograph"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Medals x 20"))
        itempool.append(world.create_item("Body Builder's Elixir"))
        itempool.append(world.create_item("Banana"))
        itempool.append(world.create_item("First-Aid Urn"))
        itempool.append(world.create_item("War-Mage Elixir"))
        itempool.append(world.create_item("War-Mage Elixir"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Shield Earring"))
        itempool.append(world.create_item("Lv 4 - Resista"))
        itempool.append(world.create_item("Lv 4 - Resista"))
        itempool.append(world.create_item("Gold x 3000"))
        itempool.append(world.create_item("Shell Earring"))
        itempool.append(world.create_item("Shell Badge"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Magical Fortification Elixir"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Kelolon Elixir"))
        itempool.append(world.create_item("Kelolon Elixir"))
        itempool.append(world.create_item("Fireplace Key"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Flame Bracelet"))
        itempool.append(world.create_item("Flame Bracelet"))
        itempool.append(world.create_item("Devee Idol"))
        itempool.append(world.create_item("Acorn Shoes"))
        itempool.append(world.create_item("Eternal Engine Bracelet"))
        itempool.append(world.create_item("Kimono Sash"))
        itempool.append(world.create_item("Kimono Sash"))
        itempool.append(world.create_item("Lv 3 - Reflect"))
        itempool.append(world.create_item("Mystery Part Alpha"))
        itempool.append(world.create_item("Lv 3 - Anchor"))
        itempool.append(world.create_item("Gravitic Ring"))
        itempool.append(world.create_item("Eternity Earring"))
        itempool.append(world.create_item("Lv 4 - Kelolon"))
        itempool.append(world.create_item("Zephyr Chocolate"))
        itempool.append(world.create_item("Poo Bracelet"))
        itempool.append(world.create_item("Lv 6 - Groundus"))
        itempool.append(world.create_item("Lv 5 - Waterus"))
        itempool.append(world.create_item("Medals x 25"))
        itempool.append(world.create_item("Alacrity Elixir"))
        itempool.append(world.create_item("Mirror Earring"))
        itempool.append(world.create_item("Scarf"))
        itempool.append(world.create_item("Gem of Jibral"))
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
        itempool.append(world.create_item("Eternal Engine Necklace"))
        itempool.append(world.create_item("Coating Part B"))
        itempool.append(world.create_item("Ghost-Crusher Bracelet"))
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
        itempool.append(world.create_item("Eyepatch"))
        itempool.append(world.create_item("Eyepatch"))
        itempool.append(world.create_item("Eyepatch"))
        itempool.append(world.create_item("Forbidden Crystals"))
        itempool.append(world.create_item("Forbidden Crystals"))
        itempool.append(world.create_item("Missile Upgrade Part B"))
        itempool.append(world.create_item("Mirror Bracelet"))
        itempool.append(world.create_item("Special Gift Card"))
        itempool.append(world.create_item("Special Gift Card"))
        itempool.append(world.create_item("Ordeal Bracelet"))
        itempool.append(world.create_item("Amethyst Dragon's Fang"))
        itempool.append(world.create_item("Heatsink Parts"))
        itempool.append(world.create_item("Medals x 30"))
        itempool.append(world.create_item("Fire Necklace"))
        itempool.append(world.create_item("Blizzard Dragon's Fang"))
        itempool.append(world.create_item("Wind Ring"))
        itempool.append(world.create_item("Medals x 13"))
        itempool.append(world.create_item("Sun Necklace"))
        itempool.append(world.create_item("Mystery Part Trois"))
        itempool.append(world.create_item("Magic Crystal Earring"))
        itempool.append(world.create_item("Stone-Be-Gone"))
        itempool.append(world.create_item("Copper Necklace"))
        itempool.append(world.create_item("Phantom Dragon's Fang"))
        itempool.append(world.create_item("Autographed Manuscript"))

    if world.options.warpsanity == "warp_points":
        itempool.append(world.create_item("Warp Point Unlock - Drill Machine"))
        itempool.append(world.create_item("Warp Point Unlock - Ancient Hospital Ruins"))
        itempool.append(world.create_item("Warp Point Unlock - Lago Village"))
        itempool.append(world.create_item("Warp Point Unlock - Forest Camp"))
        itempool.append(world.create_item("Warp Point Unlock - Forest of the Dead"))
        itempool.append(world.create_item("Warp Point Unlock - Gul Mountains"))
        itempool.append(world.create_item("Warp Point Unlock - Talta Village"))
        itempool.append(world.create_item("Warp Point Unlock - Mural Town"))
        itempool.append(world.create_item("Warp Point Unlock - Jibral Castle Town"))
        itempool.append(world.create_item("Warp Point Unlock - Alumaru Village"))
        itempool.append(world.create_item("Warp Point Unlock - Laser Field"))
        itempool.append(world.create_item("Warp Point Unlock - Baroy Town"))
        itempool.append(world.create_item("Warp Point Unlock - Ancient Factory"))
        itempool.append(world.create_item("Warp Point Unlock - Ancient Prison - Moat"))
        itempool.append(world.create_item("Warp Point Unlock - Pachess Town"))
        itempool.append(world.create_item("Warp Point Unlock - Devour Village"))
        itempool.append(world.create_item("Warp Point Unlock - Noluta Village"))
        itempool.append(world.create_item("Warp Point Unlock - Lal Mountains Camp"))
        itempool.append(world.create_item("Warp Point Unlock - Kelaso Village"))
        itempool.append(world.create_item("Warp Point Unlock - Sea Cube"))
        itempool.append(world.create_item("Warp Point Unlock - Mecha-Robo Cube"))
        itempool.append(world.create_item("Warp Point Unlock - Primitive Cube"))
        itempool.append(world.create_item("Warp Point Unlock - Primitive Cube - Cauldron Chamber"))

    if world.options.warpsanity == "warp_keys":
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))

    if world.options.warpsanity == "warp_points_and_keys":
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))

    if world.options.skillsanity == "no_requirements_global":
        itempool.append(world.create_item("Class White Magic - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Double Item"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Meditation"))
        itempool.append(world.create_item("Class Monk - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Less Is More"))
        itempool.append(world.create_item("Class Monk - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Guard"))
        itempool.append(world.create_item("Class Guardian - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Caution"))
        itempool.append(world.create_item("Class Guardian - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Endure"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Berserker"))
        itempool.append(world.create_item("Class Assassin - Steal"))
        itempool.append(world.create_item("Class Assassin - Security"))
        itempool.append(world.create_item("Class Assassin - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Stealth"))
        itempool.append(world.create_item("Class Assassin - Surprise"))
        itempool.append(world.create_item("Class Assassin - Loot"))
        itempool.append(world.create_item("Class Assassin - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Control"))
        itempool.append(world.create_item("Class Assassin - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Skill +8"))

    if world.options.skillsanity == "requires_rank_global":
        itempool.append(world.create_item("Class White Magic - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Double Item"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Meditation"))
        itempool.append(world.create_item("Class Monk - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Less Is More"))
        itempool.append(world.create_item("Class Monk - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Guard"))
        itempool.append(world.create_item("Class Guardian - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Caution"))
        itempool.append(world.create_item("Class Guardian - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Endure"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Berserker"))
        itempool.append(world.create_item("Class Assassin - Steal"))
        itempool.append(world.create_item("Class Assassin - Security"))
        itempool.append(world.create_item("Class Assassin - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Stealth"))
        itempool.append(world.create_item("Class Assassin - Surprise"))
        itempool.append(world.create_item("Class Assassin - Loot"))
        itempool.append(world.create_item("Class Assassin - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Control"))
        itempool.append(world.create_item("Class Assassin - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Skill +8"))

    if world.options.skillsanity == "no_requirements_per_character":
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Shu - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Shu - Double Item"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Shu - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Shu - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Shu - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Jiro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Jiro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Jiro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Jiro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Jiro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Kluke - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Kluke - Double Item"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Kluke - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Kluke - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Kluke - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Zola - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Zola - Double Item"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Zola - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Zola - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Zola - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Shu - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Zola - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Shu - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Shu - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Zola - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Zola - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Zola - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Shu - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Zola - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Shu - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Shu - Meditation"))
        itempool.append(world.create_item("Class Monk - Shu - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Shu - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Shu - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Shu - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Shu - Less Is More"))
        itempool.append(world.create_item("Class Monk - Shu - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Jiro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Jiro - Meditation"))
        itempool.append(world.create_item("Class Monk - Jiro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Jiro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Jiro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Jiro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Jiro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Jiro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Kluke - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Kluke - Meditation"))
        itempool.append(world.create_item("Class Monk - Kluke - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Kluke - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Kluke - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Kluke - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Kluke - Less Is More"))
        itempool.append(world.create_item("Class Monk - Kluke - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Marumaro - Meditation"))
        itempool.append(world.create_item("Class Monk - Marumaro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Marumaro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Marumaro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Marumaro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Marumaro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Zola - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Zola - Meditation"))
        itempool.append(world.create_item("Class Monk - Zola - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Zola - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Zola - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Zola - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Zola - Less Is More"))
        itempool.append(world.create_item("Class Monk - Zola - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Shu - Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Shu - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Shu - Caution"))
        itempool.append(world.create_item("Class Guardian - Shu - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Shu - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Shu - Endure"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Shu - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Berserker"))
        itempool.append(world.create_item("Class Guardian - Jiro - Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Jiro - Caution"))
        itempool.append(world.create_item("Class Guardian - Jiro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Jiro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Jiro - Endure"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Kluke - Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Kluke - Caution"))
        itempool.append(world.create_item("Class Guardian - Kluke - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Kluke - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Kluke - Endure"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Berserker"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Caution"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Endure"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Zola - Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Zola - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Zola - Caution"))
        itempool.append(world.create_item("Class Guardian - Zola - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Zola - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Zola - Endure"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Zola - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Berserker"))
        itempool.append(world.create_item("Class Assassin - Shu - Steal"))
        itempool.append(world.create_item("Class Assassin - Shu - Security"))
        itempool.append(world.create_item("Class Assassin - Shu - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Shu - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Shu - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Shu - Stealth"))
        itempool.append(world.create_item("Class Assassin - Shu - Surprise"))
        itempool.append(world.create_item("Class Assassin - Shu - Loot"))
        itempool.append(world.create_item("Class Assassin - Shu - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Shu - Control"))
        itempool.append(world.create_item("Class Assassin - Shu - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Shu - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Jiro - Steal"))
        itempool.append(world.create_item("Class Assassin - Jiro - Security"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Jiro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Jiro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Jiro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Jiro - Loot"))
        itempool.append(world.create_item("Class Assassin - Jiro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Jiro - Control"))
        itempool.append(world.create_item("Class Assassin - Jiro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Jiro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Kluke - Steal"))
        itempool.append(world.create_item("Class Assassin - Kluke - Security"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Kluke - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Kluke - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stealth"))
        itempool.append(world.create_item("Class Assassin - Kluke - Surprise"))
        itempool.append(world.create_item("Class Assassin - Kluke - Loot"))
        itempool.append(world.create_item("Class Assassin - Kluke - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Kluke - Control"))
        itempool.append(world.create_item("Class Assassin - Kluke - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Kluke - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Steal"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Security"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Loot"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Control"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Zola - Steal"))
        itempool.append(world.create_item("Class Assassin - Zola - Security"))
        itempool.append(world.create_item("Class Assassin - Zola - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Zola - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Zola - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Zola - Stealth"))
        itempool.append(world.create_item("Class Assassin - Zola - Surprise"))
        itempool.append(world.create_item("Class Assassin - Zola - Loot"))
        itempool.append(world.create_item("Class Assassin - Zola - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Zola - Control"))
        itempool.append(world.create_item("Class Assassin - Zola - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Zola - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +8"))

    if world.options.skillsanity == "requires_rank_per_character":
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Shu - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Shu - Double Item"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Shu - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Shu - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Shu - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Jiro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Jiro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Jiro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Jiro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Jiro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Kluke - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Kluke - Double Item"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Kluke - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Kluke - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Kluke - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Zola - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Zola - Double Item"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Zola - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Zola - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Zola - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Shu - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Zola - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Shu - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Shu - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Zola - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Zola - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Zola - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Shu - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Zola - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Shu - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Shu - Meditation"))
        itempool.append(world.create_item("Class Monk - Shu - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Shu - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Shu - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Shu - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Shu - Less Is More"))
        itempool.append(world.create_item("Class Monk - Shu - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Jiro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Jiro - Meditation"))
        itempool.append(world.create_item("Class Monk - Jiro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Jiro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Jiro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Jiro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Jiro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Jiro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Kluke - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Kluke - Meditation"))
        itempool.append(world.create_item("Class Monk - Kluke - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Kluke - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Kluke - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Kluke - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Kluke - Less Is More"))
        itempool.append(world.create_item("Class Monk - Kluke - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Marumaro - Meditation"))
        itempool.append(world.create_item("Class Monk - Marumaro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Marumaro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Marumaro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Marumaro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Marumaro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Zola - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Zola - Meditation"))
        itempool.append(world.create_item("Class Monk - Zola - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Zola - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Zola - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Zola - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Zola - Less Is More"))
        itempool.append(world.create_item("Class Monk - Zola - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Shu - Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Shu - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Shu - Caution"))
        itempool.append(world.create_item("Class Guardian - Shu - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Shu - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Shu - Endure"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Shu - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Berserker"))
        itempool.append(world.create_item("Class Guardian - Jiro - Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Jiro - Caution"))
        itempool.append(world.create_item("Class Guardian - Jiro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Jiro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Jiro - Endure"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Kluke - Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Kluke - Caution"))
        itempool.append(world.create_item("Class Guardian - Kluke - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Kluke - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Kluke - Endure"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Berserker"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Caution"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Endure"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Zola - Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Zola - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Zola - Caution"))
        itempool.append(world.create_item("Class Guardian - Zola - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Zola - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Zola - Endure"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Zola - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Berserker"))
        itempool.append(world.create_item("Class Assassin - Shu - Steal"))
        itempool.append(world.create_item("Class Assassin - Shu - Security"))
        itempool.append(world.create_item("Class Assassin - Shu - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Shu - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Shu - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Shu - Stealth"))
        itempool.append(world.create_item("Class Assassin - Shu - Surprise"))
        itempool.append(world.create_item("Class Assassin - Shu - Loot"))
        itempool.append(world.create_item("Class Assassin - Shu - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Shu - Control"))
        itempool.append(world.create_item("Class Assassin - Shu - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Shu - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Jiro - Steal"))
        itempool.append(world.create_item("Class Assassin - Jiro - Security"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Jiro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Jiro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Jiro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Jiro - Loot"))
        itempool.append(world.create_item("Class Assassin - Jiro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Jiro - Control"))
        itempool.append(world.create_item("Class Assassin - Jiro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Jiro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Kluke - Steal"))
        itempool.append(world.create_item("Class Assassin - Kluke - Security"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Kluke - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Kluke - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stealth"))
        itempool.append(world.create_item("Class Assassin - Kluke - Surprise"))
        itempool.append(world.create_item("Class Assassin - Kluke - Loot"))
        itempool.append(world.create_item("Class Assassin - Kluke - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Kluke - Control"))
        itempool.append(world.create_item("Class Assassin - Kluke - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Kluke - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Steal"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Security"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Loot"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Control"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Zola - Steal"))
        itempool.append(world.create_item("Class Assassin - Zola - Security"))
        itempool.append(world.create_item("Class Assassin - Zola - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Zola - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Zola - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Zola - Stealth"))
        itempool.append(world.create_item("Class Assassin - Zola - Surprise"))
        itempool.append(world.create_item("Class Assassin - Zola - Loot"))
        itempool.append(world.create_item("Class Assassin - Zola - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Zola - Control"))
        itempool.append(world.create_item("Class Assassin - Zola - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Zola - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +8"))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    
    world.multiworld.itempool += itempool