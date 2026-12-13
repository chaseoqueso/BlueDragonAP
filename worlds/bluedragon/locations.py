from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import BlueDragonWorld

LOCATION_NAME_TO_ID = {

    ###############
    # chestsanity #
    ###############

    # Alumaru Village
    "Alumaru Village Chest ID #106" : 0,
    "Alumaru Village Chest ID #107" : 1,
    "Alumaru Village Chest ID #109" : 2,
    "Alumaru Village Chest ID #110" : 3,
    "Alumaru Village Chest ID #149" : 4,
    "Alumaru Village Chest ID #31" : 5,
    "Alumaru Village Chest ID #71" : 6,
    "Alumaru Village Chest ID #73" : 7,
    # Alumaru Village - Inn - 2F
    "Alumaru Village - Inn - 2F Chest ID #3" : 8,
    "Alumaru Village - Inn - 2F Chest ID #4" : 9,
    "Alumaru Village - Inn - 2F Chest ID #5" : 10,
    # Alumaru Village - Scholar's House
    "Alumaru Village - Scholar's House Chest ID #12" : 11,
    # Alumaru Village - Sura-Sura's Friend's House
    "Alumaru Village - Sura-Sura's Friend's House Chest ID #11" : 12,
    "Alumaru Village - Sura-Sura's Friend's House Chest ID #12" : 13,
    "Alumaru Village - Sura-Sura's Friend's House Chest ID #13" : 14,
    "Alumaru Village - Sura-Sura's Friend's House Chest ID #14" : 15,
    # Ancient Factory
    "Ancient Factory Chest ID #102" : 16,
    "Ancient Factory Chest ID #103" : 17,
    "Ancient Factory Chest ID #104" : 18,
    "Ancient Factory Chest ID #107" : 19,
    "Ancient Factory Chest ID #108" : 20,
    "Ancient Factory Chest ID #116" : 21,
    "Ancient Factory Chest ID #181" : 22,
    "Ancient Factory Chest ID #185" : 23,
    "Ancient Factory Chest ID #186" : 24,
    "Ancient Factory Chest ID #187" : 25,
    "Ancient Factory Chest ID #195" : 26,
    "Ancient Factory Chest ID #196" : 27,
    "Ancient Factory Chest ID #209" : 28,
    "Ancient Factory Chest ID #217" : 29,
    "Ancient Factory Chest ID #231" : 30,
    "Ancient Factory Chest ID #239" : 31,
    "Ancient Factory Chest ID #92" : 32,
    "Ancient Factory Chest ID #94" : 33,
    "Ancient Factory Chest ID #95" : 34,
    # Ancient Hospital Ruins - 1F
    "Ancient Hospital Ruins - 1F Chest ID #17" : 35,
    "Ancient Hospital Ruins - 1F Chest ID #19" : 36,
    "Ancient Hospital Ruins - 1F Chest ID #23" : 37,
    "Ancient Hospital Ruins - 1F Chest ID #24" : 38,
    "Ancient Hospital Ruins - 1F Chest ID #26" : 39,
    "Ancient Hospital Ruins - 1F Chest ID #38" : 40,
    "Ancient Hospital Ruins - 1F Chest ID #41" : 41,
    "Ancient Hospital Ruins - 1F Chest ID #47" : 42,
    "Ancient Hospital Ruins - 1F Chest ID #49" : 43,
    # Ancient Hospital Ruins - 2F
    "Ancient Hospital Ruins - 2F Chest ID #44" : 44,
    "Ancient Hospital Ruins - 2F Chest ID #50" : 45,
    "Ancient Hospital Ruins - 2F Chest ID #56" : 46,
    "Ancient Hospital Ruins - 2F Chest ID #58" : 47,
    "Ancient Hospital Ruins - 2F Chest ID #59" : 48,
    "Ancient Hospital Ruins - 2F Chest ID #84" : 49,
    "Ancient Hospital Ruins - 2F Chest ID #86" : 50,
    "Ancient Hospital Ruins - 2F Chest ID #87" : 51,
    "Ancient Hospital Ruins - 2F Chest ID #88" : 52,
    "Ancient Hospital Ruins - 2F Chest ID #92" : 53,
    "Ancient Hospital Ruins - 2F Chest ID #93" : 54,
    # Ancient Hospital Ruins - 3F
    "Ancient Hospital Ruins - 3F Chest ID #26" : 55,
    "Ancient Hospital Ruins - 3F Chest ID #35" : 56,
    "Ancient Hospital Ruins - 3F Chest ID #36" : 57,
    "Ancient Hospital Ruins - 3F Chest ID #37" : 58,
    "Ancient Hospital Ruins - 3F Chest ID #51" : 59,
    "Ancient Hospital Ruins - 3F Chest ID #52" : 60,
    "Ancient Hospital Ruins - 3F Chest ID #66" : 61,
    "Ancient Hospital Ruins - 3F Chest ID #67" : 62,
    "Ancient Hospital Ruins - 3F Chest ID #68" : 63,
    "Ancient Hospital Ruins - 3F Chest ID #69" : 64,
    "Ancient Hospital Ruins - 3F Chest ID #71" : 65,
    # Ancient Hospital Ruins - Entrance
    "Ancient Hospital Ruins - Entrance Chest ID #10" : 66,
    "Ancient Hospital Ruins - Entrance Chest ID #11" : 67,
    # Ancient Hospital Ruins - Hall
    "Ancient Hospital Ruins - Hall Chest ID #18" : 68,
    "Ancient Hospital Ruins - Hall Chest ID #19" : 69,
    "Ancient Hospital Ruins - Hall Chest ID #20" : 70,
    # Ancient Hospital Ruins - Urn Room
    "Ancient Hospital Ruins - Urn Room Chest ID #15" : 71,
    "Ancient Hospital Ruins - Urn Room Chest ID #27" : 72,
    "Ancient Hospital Ruins - Urn Room Chest ID #30" : 73,
    # Ancient Prison - Moat
    "Ancient Prison - Moat Chest ID #106" : 74,
    "Ancient Prison - Moat Chest ID #108" : 75,
    "Ancient Prison - Moat Chest ID #110" : 76,
    "Ancient Prison - Moat Chest ID #111" : 77,
    "Ancient Prison - Moat Chest ID #189" : 78,
    # Ancient Ruins - Caverns
    "Ancient Ruins - Caverns Chest ID #22" : 79,
    "Ancient Ruins - Caverns Chest ID #23" : 80,
    "Ancient Ruins - Caverns Chest ID #25" : 81,
    "Ancient Ruins - Caverns Chest ID #26" : 82,
    "Ancient Ruins - Caverns Chest ID #27" : 83,
    "Ancient Ruins - Caverns Chest ID #28" : 84,
    "Ancient Ruins - Caverns Chest ID #30" : 85,
    "Ancient Ruins - Caverns Chest ID #35" : 86,
    "Ancient Ruins - Caverns Chest ID #37" : 87,
    "Ancient Ruins - Caverns Chest ID #47" : 88,
    "Ancient Ruins - Caverns Chest ID #48" : 89,
    "Ancient Ruins - Caverns Chest ID #49" : 90,
    "Ancient Ruins - Caverns Chest ID #54" : 91,
    # Ancient Ruins - Forest
    "Ancient Ruins - Forest Chest ID #128" : 92,
    "Ancient Ruins - Forest Chest ID #132" : 93,
    "Ancient Ruins - Forest Chest ID #14" : 94,
    "Ancient Ruins - Forest Chest ID #152" : 95,
    "Ancient Ruins - Forest Chest ID #54" : 96,
    "Ancient Ruins - Forest Chest ID #55" : 97,
    "Ancient Ruins - Forest Chest ID #56" : 98,
    "Ancient Ruins - Forest Chest ID #57" : 99,
    "Ancient Ruins - Forest Chest ID #58" : 100,
    "Ancient Ruins - Forest Chest ID #59" : 101,
    "Ancient Ruins - Forest Chest ID #60" : 102,
    "Ancient Ruins - Forest Chest ID #61" : 103,
    "Ancient Ruins - Forest Chest ID #62" : 104,
    "Ancient Ruins - Forest Chest ID #63" : 105,
    "Ancient Ruins - Forest Chest ID #64" : 106,
    "Ancient Ruins - Forest Chest ID #65" : 107,
    # Aurora Ruins
    "Aurora Ruins Chest ID #18" : 108,
    "Aurora Ruins Chest ID #24" : 109,
    # Baroy Town
    "Baroy Town Chest ID #35" : 110,
    "Baroy Town Chest ID #91" : 111,
    # Baroy Town - Control Room
    "Baroy Town - Control Room Chest ID #4" : 112,
    # Baroy Town - Gate Room
    "Baroy Town - Gate Room Chest ID #37" : 113,
    # Baroy Town - House Near Temple
    "Baroy Town - House Near Temple Chest ID #6" : 114,
    "Baroy Town - House Near Temple Chest ID #7" : 115,
    "Baroy Town - House Near Temple Chest ID #8" : 116,
    # Baroy Town - House by General Store
    "Baroy Town - House by General Store Chest ID #6" : 117,
    "Baroy Town - House by General Store Chest ID #7" : 118,
    "Baroy Town - House by General Store Chest ID #8" : 119,
    # Baroy Town - Inn - 2F
    "Baroy Town - Inn - 2F Chest ID #3" : 120,
    "Baroy Town - Inn - 2F Chest ID #4" : 121,
    "Baroy Town - Inn - 2F Chest ID #5" : 122,
    "Baroy Town - Inn - 2F Chest ID #6" : 123,
    # Baroy Town - Maintenance Room
    "Baroy Town - Maintenance Room Chest ID #4" : 124,
    # Baroy Town - Rebuilding Garage
    "Baroy Town - Rebuilding Garage Chest ID #10" : 125,
    "Baroy Town - Rebuilding Garage Chest ID #11" : 126,
    "Baroy Town - Rebuilding Garage Chest ID #8" : 127,
    "Baroy Town - Rebuilding Garage Chest ID #9" : 128,
    # Baroy Town - Temple Basement
    "Baroy Town - Temple Basement Chest ID #12" : 129,
    "Baroy Town - Temple Basement Chest ID #13" : 130,
    # Baroy Town - Waiting Room - 1F
    "Baroy Town - Waiting Room - 1F Chest ID #10" : 131,
    "Baroy Town - Waiting Room - 1F Chest ID #11" : 132,
    "Baroy Town - Waiting Room - 1F Chest ID #12" : 133,
    # Baroy Town - Waiting Room - 2F
    "Baroy Town - Waiting Room - 2F Chest ID #5" : 134,
    # Devour Forest
    "Devour Forest Chest ID #116" : 135,
    "Devour Forest Chest ID #117" : 136,
    "Devour Forest Chest ID #118" : 137,
    "Devour Forest Chest ID #119" : 138,
    "Devour Forest Chest ID #120" : 139,
    "Devour Forest Chest ID #121" : 140,
    "Devour Forest Chest ID #122" : 141,
    "Devour Forest Chest ID #129" : 142,
    "Devour Forest Chest ID #157" : 143,
    "Devour Forest Chest ID #183" : 144,
    "Devour Forest Chest ID #184" : 145,
    "Devour Forest Chest ID #191" : 146,
    "Devour Forest Chest ID #202" : 147,
    "Devour Forest Chest ID #203" : 148,
    "Devour Forest Chest ID #204" : 149,
    "Devour Forest Chest ID #205" : 150,
    "Devour Forest Chest ID #22" : 151,
    "Devour Forest Chest ID #26" : 152,
    "Devour Forest Chest ID #40" : 153,
    # Devour Village
    "Devour Village Chest ID #101" : 154,
    "Devour Village Chest ID #102" : 155,
    "Devour Village Chest ID #111" : 156,
    "Devour Village Chest ID #40" : 157,
    # Devour Village - Inn
    "Devour Village - Inn Chest ID #15" : 158,
    "Devour Village - Inn Chest ID #16" : 159,
    # Devour Village - Old Lady's House - 1F
    "Devour Village - Old Lady's House - 1F Chest ID #10" : 160,
    "Devour Village - Old Lady's House - 1F Chest ID #11" : 161,
    # Devour Village - Old Lady's House - 2F
    "Devour Village - Old Lady's House - 2F Chest ID #8" : 162,
    "Devour Village - Old Lady's House - 2F Chest ID #9" : 163,
    # Devour Village - Private House
    "Devour Village - Private House Chest ID #5" : 164,
    "Devour Village - Private House Chest ID #6" : 165,
    "Devour Village - Private House Chest ID #7" : 166,
    "Devour Village - Private House Chest ID #8" : 167,
    # Devour Village - Private House - Village Outskirts
    "Devour Village - Private House - Village Outskirts Chest ID #10" : 168,
    "Devour Village - Private House - Village Outskirts Chest ID #7" : 169,
    "Devour Village - Private House - Village Outskirts Chest ID #8" : 170,
    "Devour Village - Private House - Village Outskirts Chest ID #9" : 171,
    # Drill Machine - 1F
    "Drill Machine - 1F Chest ID #22" : 172,
    "Drill Machine - 1F Chest ID #23" : 173,
    "Drill Machine - 1F Chest ID #24" : 174,
    "Drill Machine - 1F Chest ID #26" : 175,
    "Drill Machine - 1F Chest ID #27" : 176,
    # Drill Machine - 2F
    "Drill Machine - 2F Chest ID #11" : 177,
    "Drill Machine - 2F Chest ID #12" : 178,
    "Drill Machine - 2F Chest ID #24" : 179,
    "Drill Machine - 2F Chest ID #25" : 180,
    "Drill Machine - 2F Chest ID #26" : 181,
    "Drill Machine - 2F Chest ID #29" : 182,
    # Exile Forest - Caverns
    "Exile Forest - Caverns Chest ID #11" : 183,
    "Exile Forest - Caverns Chest ID #7" : 184,
    "Exile Forest - Caverns Chest ID #8" : 185,
    # Flying Fortress
    "Flying Fortress Chest ID #17" : 186,
    "Flying Fortress Chest ID #55" : 187,
    "Flying Fortress Chest ID #56" : 188,
    "Flying Fortress Chest ID #57" : 189,
    "Flying Fortress Chest ID #8" : 190,
    # Flying Fortress - 1F
    "Flying Fortress - 1F Chest ID #13" : 191,
    "Flying Fortress - 1F Chest ID #15" : 192,
    "Flying Fortress - 1F Chest ID #20" : 193,
    "Flying Fortress - 1F Chest ID #27" : 194,
    # Flying Fortress - 2F
    "Flying Fortress - 2F Chest ID #107" : 195,
    "Flying Fortress - 2F Chest ID #108" : 196,
    "Flying Fortress - 2F Chest ID #109" : 197,
    "Flying Fortress - 2F Chest ID #42" : 198,
    "Flying Fortress - 2F Chest ID #45" : 199,
    "Flying Fortress - 2F Chest ID #47" : 200,
    "Flying Fortress - 2F Chest ID #48" : 201,
    "Flying Fortress - 2F Chest ID #49" : 202,
    "Flying Fortress - 2F Chest ID #51" : 203,
    "Flying Fortress - 2F Chest ID #52" : 204,
    "Flying Fortress - 2F Chest ID #53" : 205,
    "Flying Fortress - 2F Chest ID #91" : 206,
    "Flying Fortress - 2F Chest ID #92" : 207,
    "Flying Fortress - 2F Chest ID #94" : 208,
    "Flying Fortress - 2F Chest ID #95" : 209,
    "Flying Fortress - 2F Chest ID #96" : 210,
    # Forest of the Dead
    "Forest of the Dead Chest ID #10" : 211,
    "Forest of the Dead Chest ID #100" : 212,
    "Forest of the Dead Chest ID #101" : 213,
    "Forest of the Dead Chest ID #102" : 214,
    "Forest of the Dead Chest ID #103" : 215,
    "Forest of the Dead Chest ID #104" : 216,
    "Forest of the Dead Chest ID #105" : 217,
    "Forest of the Dead Chest ID #106" : 218,
    "Forest of the Dead Chest ID #107" : 219,
    "Forest of the Dead Chest ID #108" : 220,
    "Forest of the Dead Chest ID #109" : 221,
    "Forest of the Dead Chest ID #11" : 222,
    "Forest of the Dead Chest ID #110" : 223,
    "Forest of the Dead Chest ID #111" : 224,
    "Forest of the Dead Chest ID #112" : 225,
    "Forest of the Dead Chest ID #113" : 226,
    "Forest of the Dead Chest ID #114" : 227,
    "Forest of the Dead Chest ID #115" : 228,
    "Forest of the Dead Chest ID #116" : 229,
    "Forest of the Dead Chest ID #117" : 230,
    "Forest of the Dead Chest ID #118" : 231,
    "Forest of the Dead Chest ID #119" : 232,
    "Forest of the Dead Chest ID #130" : 233,
    "Forest of the Dead Chest ID #145" : 234,
    "Forest of the Dead Chest ID #154" : 235,
    "Forest of the Dead Chest ID #158" : 236,
    "Forest of the Dead Chest ID #167" : 237,
    "Forest of the Dead Chest ID #168" : 238,
    "Forest of the Dead Chest ID #178" : 239,
    "Forest of the Dead Chest ID #9" : 240,
    "Forest of the Dead Chest ID #99" : 241,
    # Gul Mountains
    "Gul Mountains Chest ID #10" : 242,
    "Gul Mountains Chest ID #100" : 243,
    "Gul Mountains Chest ID #101" : 244,
    "Gul Mountains Chest ID #102" : 245,
    "Gul Mountains Chest ID #105" : 246,
    "Gul Mountains Chest ID #106" : 247,
    "Gul Mountains Chest ID #109" : 248,
    "Gul Mountains Chest ID #11" : 249,
    "Gul Mountains Chest ID #12" : 250,
    "Gul Mountains Chest ID #73" : 251,
    "Gul Mountains Chest ID #74" : 252,
    "Gul Mountains Chest ID #77" : 253,
    "Gul Mountains Chest ID #8" : 254,
    "Gul Mountains Chest ID #84" : 255,
    "Gul Mountains Chest ID #85" : 256,
    "Gul Mountains Chest ID #86" : 257,
    "Gul Mountains Chest ID #87" : 258,
    "Gul Mountains Chest ID #88" : 259,
    "Gul Mountains Chest ID #9" : 260,
    "Gul Mountains Chest ID #94" : 261,
    "Gul Mountains Chest ID #95" : 262,
    "Gul Mountains Chest ID #96" : 263,
    "Gul Mountains Chest ID #97" : 264,
    "Gul Mountains Chest ID #98" : 265,
    "Gul Mountains Chest ID #99" : 266,
    # Head Doctor's Room
    "Head Doctor's Room Chest ID #13" : 267,
    "Head Doctor's Room Chest ID #20" : 268,
    "Head Doctor's Room Chest ID #26" : 269,
    "Head Doctor's Room Chest ID #4" : 270,
    # Jibral Castle - 1F Great Hall
    "Jibral Castle - 1F Great Hall Chest ID #24" : 271,
    "Jibral Castle - 1F Great Hall Chest ID #63" : 272,
    "Jibral Castle - 1F Great Hall Chest ID #72" : 273,
    "Jibral Castle - 1F Great Hall Chest ID #76" : 274,
    # Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters
    "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters Chest ID #10" : 275,
    "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters Chest ID #11" : 276,
    "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters Chest ID #12" : 277,
    # Jibral Castle - 1F Great Hall - Eternal Engine Lab
    "Jibral Castle - 1F Great Hall - Eternal Engine Lab Chest ID #10" : 278,
    # Jibral Castle - 1F Great Hall - Guest Quarters
    "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #13" : 279,
    "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #14" : 280,
    "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #15" : 281,
    "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #16" : 282,
    "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #17" : 283,
    # Jibral Castle - 1F Great Hall - King's Quarters
    "Jibral Castle - 1F Great Hall - King's Quarters Chest ID #8" : 284,
    # Jibral Castle - 1F Great Hall - Kitchen
    "Jibral Castle - 1F Great Hall - Kitchen Chest ID #10" : 285,
    # Jibral Castle - 1F Great Hall - Lounge
    "Jibral Castle - 1F Great Hall - Lounge Chest ID #7" : 286,
    # Jibral Castle - 1F Great Hall - Minister of State's Hall
    "Jibral Castle - 1F Great Hall - Minister of State's Hall Chest ID #4" : 287,
    # Jibral Castle - 1F Great Hall - Senior Minister's Hall
    "Jibral Castle - 1F Great Hall - Senior Minister's Hall Chest ID #26" : 288,
    "Jibral Castle - 1F Great Hall - Senior Minister's Hall Chest ID #34" : 289,
    # Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters
    "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #11" : 290,
    "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #12" : 291,
    "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #13" : 292,
    "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #14" : 293,
    "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #15" : 294,
    # Jibral Castle - 1F Great Hall - Zola's Quarters
    "Jibral Castle - 1F Great Hall - Zola's Quarters Chest ID #19" : 295,
    "Jibral Castle - 1F Great Hall - Zola's Quarters Chest ID #23" : 296,
    "Jibral Castle - 1F Great Hall - Zola's Quarters Chest ID #24" : 297,
    # Jibral Castle - Basement Hallway
    "Jibral Castle - Basement Hallway Chest ID #24" : 298,
    "Jibral Castle - Basement Hallway Chest ID #25" : 299,
    "Jibral Castle - Basement Hallway Chest ID #28" : 300,
    "Jibral Castle - Basement Hallway Chest ID #29" : 301,
    # Jibral Castle - Inner Courtyard
    "Jibral Castle - Inner Courtyard Chest ID #10" : 302,
    "Jibral Castle - Inner Courtyard Chest ID #5" : 303,
    # Jibral Castle Town
    "Jibral Castle Town Chest ID #113" : 304,
    "Jibral Castle Town Chest ID #137" : 305,
    "Jibral Castle Town Chest ID #142" : 306,
    "Jibral Castle Town Chest ID #145" : 307,
    "Jibral Castle Town Chest ID #190" : 308,
    "Jibral Castle Town Chest ID #191" : 309,
    "Jibral Castle Town Chest ID #192" : 310,
    "Jibral Castle Town Chest ID #35" : 311,
    "Jibral Castle Town Chest ID #40" : 312,
    "Jibral Castle Town Chest ID #42" : 313,
    # Jibral Castle Town - Bell Tower
    "Jibral Castle Town - Bell Tower Chest ID #25" : 314,
    "Jibral Castle Town - Bell Tower Chest ID #33" : 315,
    # Jibral Castle Town - Bell Tower - Bodyguard's Office
    "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #15" : 316,
    "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #4" : 317,
    "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #8" : 318,
    "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #9" : 319,
    # Jibral Castle Town - Bell Tower - Cafe Jibral
    "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #12" : 320,
    "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #14" : 321,
    "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #20" : 322,
    "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #27" : 323,
    "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #8" : 324,
    # Jibral Castle Town - Bell Tower - House by the Fountain
    "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #10" : 325,
    "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #3" : 326,
    "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #6" : 327,
    "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #7" : 328,
    "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #8" : 329,
    # Jibral Castle Town - Bell Tower - Inn - 1F
    "Jibral Castle Town - Bell Tower - Inn - 1F Chest ID #51" : 330,
    "Jibral Castle Town - Bell Tower - Inn - 1F Chest ID #54" : 331,
    "Jibral Castle Town - Bell Tower - Inn - 1F Chest ID #55" : 332,
    # Jibral Castle Town - Bell Tower - Inn - 2F
    "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #14" : 333,
    "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #33" : 334,
    "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #34" : 335,
    "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #35" : 336,
    "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #36" : 337,
    # Jibral Castle Town - Bell Tower - Item Shop
    "Jibral Castle Town - Bell Tower - Item Shop Chest ID #6" : 338,
    # Jibral Castle Town - Bell Tower - Shady Room
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #14" : 339,
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #15" : 340,
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #16" : 341,
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #23" : 342,
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #24" : 343,
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #25" : 344,
    "Jibral Castle Town - Bell Tower - Shady Room Chest ID #26" : 345,
    # Jibral Castle Town - Bell Tower - Spell and Accessory Shop
    "Jibral Castle Town - Bell Tower - Spell and Accessory Shop Chest ID #7" : 346,
    "Jibral Castle Town - Bell Tower - Spell and Accessory Shop Chest ID #8" : 347,
    # Jibral Castle Town - Bell Tower - Vase Workshop
    "Jibral Castle Town - Bell Tower - Vase Workshop Chest ID #5" : 348,
    # Jibral Castle Town - Castle Gate
    "Jibral Castle Town - Castle Gate Chest ID #13" : 349,
    "Jibral Castle Town - Castle Gate Chest ID #15" : 350,
    # Jibral Castle Town - Inn - 2F
    "Jibral Castle Town - Inn - 2F Chest ID #14" : 351,
    "Jibral Castle Town - Inn - 2F Chest ID #33" : 352,
    "Jibral Castle Town - Inn - 2F Chest ID #34" : 353,
    "Jibral Castle Town - Inn - 2F Chest ID #35" : 354,
    "Jibral Castle Town - Inn - 2F Chest ID #36" : 355,
    # Kelaso Village
    "Kelaso Village Chest ID #33" : 356,
    "Kelaso Village Chest ID #35" : 357,
    # Kelaso Village - Feenu's House
    "Kelaso Village - Feenu's House Chest ID #16" : 358,
    "Kelaso Village - Feenu's House Chest ID #17" : 359,
    # Kelaso Village - Inn
    "Kelaso Village - Inn Chest ID #12" : 360,
    "Kelaso Village - Inn Chest ID #13" : 361,
    "Kelaso Village - Inn Chest ID #14" : 362,
    "Kelaso Village - Inn Chest ID #15" : 363,
    "Kelaso Village - Inn Chest ID #16" : 364,
    # Kelaso Village - Kelaso Lodge
    "Kelaso Village - Kelaso Lodge Chest ID #11" : 365,
    # Kelaso Village - Underground
    "Kelaso Village - Underground Chest ID #116" : 366,
    "Kelaso Village - Underground Chest ID #29" : 367,
    "Kelaso Village - Underground Chest ID #30" : 368,
    # Lago Village
    "Lago Village Chest ID #115" : 369,
    "Lago Village Chest ID #154" : 370,
    "Lago Village Chest ID #155" : 371,
    "Lago Village Chest ID #156" : 372,
    "Lago Village Chest ID #157" : 373,
    "Lago Village Chest ID #158" : 374,
    "Lago Village Chest ID #159" : 375,
    "Lago Village Chest ID #160" : 376,
    "Lago Village Chest ID #172" : 377,
    # Lago Village - Marumaro's House - 1F
    "Lago Village - Marumaro's House - 1F Chest ID #13" : 378,
    "Lago Village - Marumaro's House - 1F Chest ID #9" : 379,
    # Lago Village - Old Man's House
    "Lago Village - Old Man's House Chest ID #5" : 380,
    # Lago Village - Plant-Lover's House - 1F
    "Lago Village - Plant-Lover's House - 1F Chest ID #12" : 381,
    "Lago Village - Plant-Lover's House - 1F Chest ID #13" : 382,
    "Lago Village - Plant-Lover's House - 1F Chest ID #14" : 383,
    "Lago Village - Plant-Lover's House - 1F Chest ID #15" : 384,
    # Lago Village - Town Hall
    "Lago Village - Town Hall Chest ID #105" : 385,
    "Lago Village - Town Hall Chest ID #107" : 386,
    "Lago Village - Town Hall Chest ID #77" : 387,
    # Lago Village - Village Chief's House - Basement
    "Lago Village - Village Chief's House - Basement Chest ID #11" : 388,
    # Laser Field
    "Laser Field Chest ID #147" : 389,
    "Laser Field Chest ID #161" : 390,
    "Laser Field Chest ID #163" : 391,
    "Laser Field Chest ID #164" : 392,
    "Laser Field Chest ID #165" : 393,
    "Laser Field Chest ID #55" : 394,
    "Laser Field Chest ID #56" : 395,
    "Laser Field Chest ID #57" : 396,
    "Laser Field Chest ID #58" : 397,
    "Laser Field Chest ID #64" : 398,
    "Laser Field Chest ID #78" : 399,
    "Laser Field Chest ID #79" : 400,
    "Laser Field Chest ID #80" : 401,
    "Laser Field Chest ID #81" : 402,
    "Laser Field Chest ID #83" : 403,
    "Laser Field Chest ID #84" : 404,
    "Laser Field Chest ID #85" : 405,
    "Laser Field Chest ID #86" : 406,
    "Laser Field Chest ID #87" : 407,
    "Laser Field Chest ID #88" : 408,
    "Laser Field Chest ID #89" : 409,
    # Lot Wilderness - East
    "Lot Wilderness - East Chest ID #100" : 410,
    "Lot Wilderness - East Chest ID #101" : 411,
    "Lot Wilderness - East Chest ID #104" : 412,
    "Lot Wilderness - East Chest ID #106" : 413,
    "Lot Wilderness - East Chest ID #108" : 414,
    "Lot Wilderness - East Chest ID #26" : 415,
    "Lot Wilderness - East Chest ID #30" : 416,
    "Lot Wilderness - East Chest ID #47" : 417,
    "Lot Wilderness - East Chest ID #51" : 418,
    "Lot Wilderness - East Chest ID #55" : 419,
    "Lot Wilderness - East Chest ID #68" : 420,
    "Lot Wilderness - East Chest ID #75" : 421,
    "Lot Wilderness - East Chest ID #78" : 422,
    "Lot Wilderness - East Chest ID #92" : 423,
    "Lot Wilderness - East Chest ID #98" : 424,
    # Lot Wilderness - West
    "Lot Wilderness - West Chest ID #16" : 425,
    "Lot Wilderness - West Chest ID #17" : 426,
    "Lot Wilderness - West Chest ID #18" : 427,
    "Lot Wilderness - West Chest ID #19" : 428,
    "Lot Wilderness - West Chest ID #20" : 429,
    "Lot Wilderness - West Chest ID #54" : 430,
    "Lot Wilderness - West Chest ID #79" : 431,
    "Lot Wilderness - West Chest ID #87" : 432,
    "Lot Wilderness - West Chest ID #91" : 433,
    "Lot Wilderness - West Chest ID #95" : 434,
    # Mecha Base - 1F
    "Mecha Base - 1F Chest ID #105" : 435,
    "Mecha Base - 1F Chest ID #106" : 436,
    "Mecha Base - 1F Chest ID #107" : 437,
    "Mecha Base - 1F Chest ID #108" : 438,
    "Mecha Base - 1F Chest ID #72" : 439,
    "Mecha Base - 1F Chest ID #73" : 440,
    # Mecha Base - 2F
    "Mecha Base - 2F Chest ID #21" : 441,
    "Mecha Base - 2F Chest ID #22" : 442,
    "Mecha Base - 2F Chest ID #24" : 443,
    "Mecha Base - 2F Chest ID #42" : 444,
    # Mecha Base - 3F
    "Mecha Base - 3F Chest ID #69" : 445,
    "Mecha Base - 3F Chest ID #70" : 446,
    "Mecha Base - 3F Chest ID #86" : 447,
    "Mecha Base - 3F Chest ID #87" : 448,
    "Mecha Base - 3F Chest ID #88" : 449,
    "Mecha Base - 3F Chest ID #89" : 450,
    "Mecha Base - 3F Chest ID #91" : 451,
    "Mecha Base - 3F Chest ID #92" : 452,
    "Mecha Base - 3F Chest ID #93" : 453,
    # Mecha Base - 4F
    "Mecha Base - 4F Chest ID #29" : 454,
    "Mecha Base - 4F Chest ID #30" : 455,
    "Mecha Base - 4F Chest ID #43" : 456,
    "Mecha Base - 4F Chest ID #44" : 457,
    "Mecha Base - 4F Chest ID #45" : 458,
    "Mecha Base - 4F Chest ID #46" : 459,
    # Mecha Base - Top Floor
    "Mecha Base - Top Floor Chest ID #13" : 460,
    # Mecha Robo Cube
    "Mecha Robo Cube Chest ID #14" : 461,
    "Mecha Robo Cube Chest ID #24" : 462,
    "Mecha Robo Cube Chest ID #27" : 463,
    "Mecha Robo Cube Chest ID #28" : 464,
    "Mecha Robo Cube Chest ID #37" : 465,
    "Mecha Robo Cube Chest ID #41" : 466,
    "Mecha Robo Cube Chest ID #45" : 467,
    "Mecha Robo Cube Chest ID #54" : 468,
    "Mecha Robo Cube Chest ID #65" : 469,
    "Mecha Robo Cube Chest ID #66" : 470,
    # Mechat Crash Site
    "Mechat Crash Site Chest ID #26" : 471,
    "Mechat Crash Site Chest ID #28" : 472,
    "Mechat Crash Site Chest ID #29" : 473,
    "Mechat Crash Site Chest ID #30" : 474,
    "Mechat Crash Site Chest ID #34" : 475,
    "Mechat Crash Site Chest ID #35" : 476,
    # Mural Town
    "Mural Town Chest ID #21" : 477,
    "Mural Town Chest ID #65" : 478,
    "Mural Town Chest ID #71" : 479,
    "Mural Town Chest ID #78" : 480,
    "Mural Town Chest ID #80" : 481,
    "Mural Town Chest ID #82" : 482,
    "Mural Town Chest ID #87" : 483,
    "Mural Town Chest ID #95" : 484,
    "Mural Town Chest ID #97" : 485,
    # Mural Valley - East
    "Mural Valley - East Chest ID #102" : 486,
    "Mural Valley - East Chest ID #105" : 487,
    "Mural Valley - East Chest ID #106" : 488,
    "Mural Valley - East Chest ID #107" : 489,
    "Mural Valley - East Chest ID #109" : 490,
    "Mural Valley - East Chest ID #111" : 491,
    "Mural Valley - East Chest ID #112" : 492,
    "Mural Valley - East Chest ID #121" : 493,
    "Mural Valley - East Chest ID #122" : 494,
    "Mural Valley - East Chest ID #125" : 495,
    "Mural Valley - East Chest ID #127" : 496,
    "Mural Valley - East Chest ID #128" : 497,
    "Mural Valley - East Chest ID #129" : 498,
    "Mural Valley - East Chest ID #130" : 499,
    "Mural Valley - East Chest ID #134" : 500,
    "Mural Valley - East Chest ID #135" : 501,
    "Mural Valley - East Chest ID #69" : 502,
    "Mural Valley - East Chest ID #70" : 503,
    "Mural Valley - East Chest ID #76" : 504,
    "Mural Valley - East Chest ID #77" : 505,
    "Mural Valley - East Chest ID #81" : 506,
    "Mural Valley - East Chest ID #82" : 507,
    "Mural Valley - East Chest ID #83" : 508,
    # Mural Valley - West
    "Mural Valley - West Chest ID #103" : 509,
    "Mural Valley - West Chest ID #104" : 510,
    "Mural Valley - West Chest ID #105" : 511,
    "Mural Valley - West Chest ID #106" : 512,
    "Mural Valley - West Chest ID #107" : 513,
    "Mural Valley - West Chest ID #108" : 514,
    "Mural Valley - West Chest ID #111" : 515,
    "Mural Valley - West Chest ID #113" : 516,
    "Mural Valley - West Chest ID #115" : 517,
    "Mural Valley - West Chest ID #27" : 518,
    "Mural Valley - West Chest ID #29" : 519,
    "Mural Valley - West Chest ID #30" : 520,
    "Mural Valley - West Chest ID #31" : 521,
    "Mural Valley - West Chest ID #32" : 522,
    "Mural Valley - West Chest ID #51" : 523,
    "Mural Valley - West Chest ID #69" : 524,
    "Mural Valley - West Chest ID #70" : 525,
    "Mural Valley - West Chest ID #71" : 526,
    "Mural Valley - West Chest ID #77" : 527,
    "Mural Valley - West Chest ID #83" : 528,
    "Mural Valley - West Chest ID #84" : 529,
    "Mural Valley - West Chest ID #85" : 530,
    "Mural Valley - West Chest ID #95" : 531,
    "Mural Valley - West Chest ID #96" : 532,
    "Mural Valley - West Chest ID #99" : 533,
    # Nene's Fortress - 1F Hallway
    "Nene's Fortress - 1F Hallway Chest ID #18" : 534,
    "Nene's Fortress - 1F Hallway Chest ID #27" : 535,
    "Nene's Fortress - 1F Hallway Chest ID #28" : 536,
    # Nene's Fortress - 2F Hallway
    "Nene's Fortress - 2F Hallway Chest ID #13" : 537,
    "Nene's Fortress - 2F Hallway Chest ID #31" : 538,
    "Nene's Fortress - 2F Hallway Chest ID #43" : 539,
    # Nene's Fortress - 3F Hallway
    "Nene's Fortress - 3F Hallway Chest ID #20" : 540,
    "Nene's Fortress - 3F Hallway Chest ID #33" : 541,
    # Nene's Fortress - 4F Hallway
    "Nene's Fortress - 4F Hallway Chest ID #20" : 542,
    "Nene's Fortress - 4F Hallway Chest ID #40" : 543,
    # Nene's Fortress - 5F Hallway
    "Nene's Fortress - 5F Hallway Chest ID #38" : 544,
    "Nene's Fortress - 5F Hallway Chest ID #39" : 545,
    "Nene's Fortress - 5F Hallway Chest ID #40" : 546,
    "Nene's Fortress - 5F Hallway Chest ID #41" : 547,
    # Noluta Village
    "Noluta Village Chest ID #106" : 548,
    "Noluta Village Chest ID #107" : 549,
    "Noluta Village Chest ID #114" : 550,
    "Noluta Village Chest ID #115" : 551,
    "Noluta Village Chest ID #116" : 552,
    "Noluta Village Chest ID #117" : 553,
    "Noluta Village Chest ID #118" : 554,
    "Noluta Village Chest ID #119" : 555,
    "Noluta Village Chest ID #120" : 556,
    "Noluta Village Chest ID #121" : 557,
    "Noluta Village Chest ID #122" : 558,
    "Noluta Village Chest ID #123" : 559,
    # Noluta Village - Frado's House
    "Noluta Village - Frado's House Chest ID #6" : 560,
    # Noluta Village - Inn
    "Noluta Village - Inn Chest ID #10" : 561,
    # Noluta Village - Item Shop
    "Noluta Village - Item Shop Chest ID #8" : 562,
    "Noluta Village - Item Shop Chest ID #9" : 563,
    # Noluta Village - Old Man's House
    "Noluta Village - Old Man's House Chest ID #10" : 564,
    "Noluta Village - Old Man's House Chest ID #6" : 565,
    "Noluta Village - Old Man's House Chest ID #7" : 566,
    "Noluta Village - Old Man's House Chest ID #8" : 567,
    # Noluta Village - Spell and Accessory Shop
    "Noluta Village - Spell and Accessory Shop Chest ID #12" : 568,
    "Noluta Village - Spell and Accessory Shop Chest ID #13" : 569,
    # Pachess Town
    "Pachess Town Chest ID #101" : 570,
    "Pachess Town Chest ID #108" : 571,
    "Pachess Town Chest ID #111" : 572,
    "Pachess Town Chest ID #112" : 573,
    "Pachess Town Chest ID #114" : 574,
    "Pachess Town Chest ID #116" : 575,
    "Pachess Town Chest ID #136" : 576,
    "Pachess Town Chest ID #137" : 577,
    "Pachess Town Chest ID #158" : 578,
    "Pachess Town Chest ID #160" : 579,
    "Pachess Town Chest ID #77" : 580,
    "Pachess Town Chest ID #80" : 581,
    "Pachess Town Chest ID #82" : 582,
    "Pachess Town Chest ID #84" : 583,
    "Pachess Town Chest ID #85" : 584,
    "Pachess Town Chest ID #86" : 585,
    "Pachess Town Chest ID #87" : 586,
    "Pachess Town Chest ID #95" : 587,
    # Pachess Town - Big Family's House
    "Pachess Town - Big Family's House Chest ID #10" : 588,
    "Pachess Town - Big Family's House Chest ID #9" : 589,
    # Pachess Town - Elder's House
    "Pachess Town - Elder's House Chest ID #24" : 590,
    "Pachess Town - Elder's House Chest ID #25" : 591,
    "Pachess Town - Elder's House Chest ID #26" : 592,
    "Pachess Town - Elder's House Chest ID #27" : 593,
    # Pachess Town - Inn
    "Pachess Town - Inn Chest ID #27" : 594,
    "Pachess Town - Inn Chest ID #28" : 595,
    "Pachess Town - Inn Chest ID #29" : 596,
    "Pachess Town - Inn Chest ID #30" : 597,
    "Pachess Town - Inn Chest ID #31" : 598,
    # Pachess Town - Large Family's House
    "Pachess Town - Large Family's House Chest ID #10" : 599,
    "Pachess Town - Large Family's House Chest ID #9" : 600,
    # Pachess Town - Mr. Bederay's House
    "Pachess Town - Mr. Bederay's House Chest ID #8" : 601,
    # Pachess Town - Pacifist's House
    "Pachess Town - Pacifist's House Chest ID #6" : 602,
    # Pachess Town - Underground
    "Pachess Town - Underground Chest ID #175" : 603,
    "Pachess Town - Underground Chest ID #29" : 604,
    "Pachess Town - Underground Chest ID #34" : 605,
    "Pachess Town - Underground Chest ID #7" : 606,
    "Pachess Town - Underground Chest ID #8" : 607,
    # Primitive Cube
    "Primitive Cube Chest ID #14" : 608,
    # Primitive Cube - Cauldron Chamber
    "Primitive Cube - Cauldron Chamber Chest ID #6" : 609,
    "Primitive Cube - Cauldron Chamber Chest ID #7" : 610,
    "Primitive Cube - Cauldron Chamber Chest ID #8" : 611,
    "Primitive Cube - Cauldron Chamber Chest ID #9" : 612,
    # Primitive Cube - Level 1
    "Primitive Cube - Level 1 Chest ID #216" : 613,
    "Primitive Cube - Level 1 Chest ID #310" : 614,
    "Primitive Cube - Level 1 Chest ID #328" : 615,
    "Primitive Cube - Level 1 Chest ID #329" : 616,
    "Primitive Cube - Level 1 Chest ID #331" : 617,
    "Primitive Cube - Level 1 Chest ID #333" : 618,
    "Primitive Cube - Level 1 Chest ID #339" : 619,
    "Primitive Cube - Level 1 Chest ID #340" : 620,
    "Primitive Cube - Level 1 Chest ID #341" : 621,
    "Primitive Cube - Level 1 Chest ID #66" : 622,
    "Primitive Cube - Level 1 Chest ID #67" : 623,
    "Primitive Cube - Level 1 Chest ID #68" : 624,
    "Primitive Cube - Level 1 Chest ID #69" : 625,
    "Primitive Cube - Level 1 Chest ID #70" : 626,
    "Primitive Cube - Level 1 Chest ID #71" : 627,
    "Primitive Cube - Level 1 Chest ID #72" : 628,
    "Primitive Cube - Level 1 Chest ID #73" : 629,
    "Primitive Cube - Level 1 Chest ID #74" : 630,
    "Primitive Cube - Level 1 Chest ID #75" : 631,
    "Primitive Cube - Level 1 Chest ID #76" : 632,
    "Primitive Cube - Level 1 Chest ID #77" : 633,
    "Primitive Cube - Level 1 Chest ID #78" : 634,
    "Primitive Cube - Level 1 Chest ID #79" : 635,
    "Primitive Cube - Level 1 Chest ID #80" : 636,
    "Primitive Cube - Level 1 Chest ID #81" : 637,
    "Primitive Cube - Level 1 Chest ID #82" : 638,
    "Primitive Cube - Level 1 Chest ID #83" : 639,
    "Primitive Cube - Level 1 Chest ID #84" : 640,
    "Primitive Cube - Level 1 Chest ID #85" : 641,
    "Primitive Cube - Level 1 Chest ID #86" : 642,
    # Primitive Cube - Level 2
    "Primitive Cube - Level 2 Chest ID #125" : 643,
    "Primitive Cube - Level 2 Chest ID #40" : 644,
    "Primitive Cube - Level 2 Chest ID #41" : 645,
    "Primitive Cube - Level 2 Chest ID #42" : 646,
    "Primitive Cube - Level 2 Chest ID #43" : 647,
    "Primitive Cube - Level 2 Chest ID #44" : 648,
    "Primitive Cube - Level 2 Chest ID #45" : 649,
    "Primitive Cube - Level 2 Chest ID #46" : 650,
    "Primitive Cube - Level 2 Chest ID #47" : 651,
    # Road to Jibral
    "Road to Jibral Chest ID #102" : 652,
    "Road to Jibral Chest ID #24" : 653,
    # Sea Cube - Deepest Area
    "Sea Cube - Deepest Area Chest ID #61" : 654,
    "Sea Cube - Deepest Area Chest ID #62" : 655,
    "Sea Cube - Deepest Area Chest ID #63" : 656,
    "Sea Cube - Deepest Area Chest ID #64" : 657,
    "Sea Cube - Deepest Area Chest ID #66" : 658,
    "Sea Cube - Deepest Area Chest ID #67" : 659,
    "Sea Cube - Deepest Area Chest ID #68" : 660,
    "Sea Cube - Deepest Area Chest ID #86" : 661,
    "Sea Cube - Deepest Area Chest ID #87" : 662,
    # Sea Cube - Hall
    "Sea Cube - Hall Chest ID #9" : 663,
    # Sea Cube - Level 1
    "Sea Cube - Level 1 Chest ID #81" : 664,
    "Sea Cube - Level 1 Chest ID #82" : 665,
    "Sea Cube - Level 1 Chest ID #83" : 666,
    # Sea Cube - Level 2
    "Sea Cube - Level 2 Chest ID #51" : 667,
    "Sea Cube - Level 2 Chest ID #53" : 668,
    "Sea Cube - Level 2 Chest ID #54" : 669,
    "Sea Cube - Level 2 Chest ID #55" : 670,
    "Sea Cube - Level 2 Chest ID #56" : 671,
    # Sea Cube - Level 3
    "Sea Cube - Level 3 Chest ID #10" : 672,
    "Sea Cube - Level 3 Chest ID #30" : 673,
    "Sea Cube - Level 3 Chest ID #31" : 674,
    "Sea Cube - Level 3 Chest ID #37" : 675,
    "Sea Cube - Level 3 Chest ID #48" : 676,
    "Sea Cube - Level 3 Chest ID #49" : 677,
    "Sea Cube - Level 3 Chest ID #9" : 678,
    # Sheep Tribe Camp - Forest
    "Sheep Tribe Camp - Forest Chest ID #44" : 679,
    "Sheep Tribe Camp - Forest Chest ID #45" : 680,
    "Sheep Tribe Camp - Forest Chest ID #46" : 681,
    "Sheep Tribe Camp - Forest Chest ID #47" : 682,
    # Sheep Tribe Camp - Lal Mountains
    "Sheep Tribe Camp - Lal Mountains Chest ID #20" : 683,
    "Sheep Tribe Camp - Lal Mountains Chest ID #26" : 684,
    "Sheep Tribe Camp - Lal Mountains Chest ID #28" : 685,
    "Sheep Tribe Camp - Lal Mountains Chest ID #29" : 686,
    "Sheep Tribe Camp - Lal Mountains Chest ID #32" : 687,
    "Sheep Tribe Camp - Lal Mountains Chest ID #33" : 688,
    "Sheep Tribe Camp - Lal Mountains Chest ID #34" : 689,
    "Sheep Tribe Camp - Lal Mountains Chest ID #37" : 690,
    "Sheep Tribe Camp - Lal Mountains Chest ID #6" : 691,
    # Sheep Tribe Camp - Wilderness
    "Sheep Tribe Camp - Wilderness Chest ID #24" : 692,
    "Sheep Tribe Camp - Wilderness Chest ID #45" : 693,
    "Sheep Tribe Camp - Wilderness Chest ID #52" : 694,
    "Sheep Tribe Camp - Wilderness Chest ID #55" : 695,
    "Sheep Tribe Camp - Wilderness Chest ID #56" : 696,
    "Sheep Tribe Camp - Wilderness Chest ID #61" : 697,
    # Talta Village
    "Talta Village Chest ID #111" : 698,
    "Talta Village Chest ID #112" : 699,
    "Talta Village Chest ID #113" : 700,
    "Talta Village Chest ID #114" : 701,
    "Talta Village Chest ID #115" : 702,
    "Talta Village Chest ID #26" : 703,
    "Talta Village Chest ID #51" : 704,
    "Talta Village Chest ID #52" : 705,
    "Talta Village Chest ID #53" : 706,
    "Talta Village Chest ID #54" : 707,
    "Talta Village Chest ID #55" : 708,
    "Talta Village Chest ID #58" : 709,
    "Talta Village Chest ID #70" : 710,
    "Talta Village Chest ID #71" : 711,
    "Talta Village Chest ID #73" : 712,
    "Talta Village Chest ID #74" : 713,
    "Talta Village Chest ID #75" : 714,
    "Talta Village Chest ID #76" : 715,
    "Talta Village Chest ID #77" : 716,
    "Talta Village Chest ID #78" : 717,
    "Talta Village Chest ID #79" : 718,
    "Talta Village Chest ID #89" : 719,
    "Talta Village Chest ID #96" : 720,
    # Talta Village - Inn
    "Talta Village - Inn Chest ID #11" : 721,
    "Talta Village - Inn Chest ID #12" : 722,
    "Talta Village - Inn Chest ID #13" : 723,
    "Talta Village - Inn Chest ID #3" : 724,
    "Talta Village - Inn Chest ID #9" : 725,
    # Talta Village - Item Shop
    "Talta Village - Item Shop Chest ID #11" : 726,
    "Talta Village - Item Shop Chest ID #12" : 727,
    "Talta Village - Item Shop Chest ID #13" : 728,
    "Talta Village - Item Shop Chest ID #14" : 729,
    "Talta Village - Item Shop Chest ID #3" : 730,
    # Talta Village - Jiro's House - 1F
    "Talta Village - Jiro's House - 1F Chest ID #11" : 731,
    "Talta Village - Jiro's House - 1F Chest ID #12" : 732,
    # Talta Village - Jiro's House - 2F
    "Talta Village - Jiro's House - 2F Chest ID #11" : 733,
    # Talta Village - Kluke's House - 1F
    "Talta Village - Kluke's House - 1F Chest ID #14" : 734,
    # Talta Village - Private House
    "Talta Village - Private House Chest ID #6" : 735,
    # Talta Village - Shu's House
    "Talta Village - Shu's House Chest ID #10" : 736,
    "Talta Village - Shu's House Chest ID #11" : 737,
    # Talta Village Camp
    "Talta Village Camp Chest ID #41" : 738,
    "Talta Village Camp Chest ID #57" : 739,
    "Talta Village Camp Chest ID #58" : 740,
    "Talta Village Camp Chest ID #59" : 741,
    # Treasure Storehouse
    "Treasure Storehouse Chest ID #10" : 742,
    "Treasure Storehouse Chest ID #11" : 743,
    "Treasure Storehouse Chest ID #12" : 744,
    "Treasure Storehouse Chest ID #13" : 745,
    "Treasure Storehouse Chest ID #14" : 746,
    "Treasure Storehouse Chest ID #15" : 747,
    "Treasure Storehouse Chest ID #16" : 748,
    "Treasure Storehouse Chest ID #17" : 749,
    "Treasure Storehouse Chest ID #9" : 750,
    # Treasure Storehouse - 1B
    "Treasure Storehouse - 1B Chest ID #30" : 751,
    "Treasure Storehouse - 1B Chest ID #31" : 752,
    "Treasure Storehouse - 1B Chest ID #32" : 753,
    "Treasure Storehouse - 1B Chest ID #33" : 754,
    "Treasure Storehouse - 1B Chest ID #34" : 755,
    "Treasure Storehouse - 1B Chest ID #44" : 756,
    "Treasure Storehouse - 1B Chest ID #45" : 757,
    "Treasure Storehouse - 1B Chest ID #46" : 758,
    "Treasure Storehouse - 1B Chest ID #47" : 759,
    "Treasure Storehouse - 1B Chest ID #48" : 760,
    "Treasure Storehouse - 1B Chest ID #49" : 761,
    "Treasure Storehouse - 1B Chest ID #50" : 762,
    "Treasure Storehouse - 1B Chest ID #51" : 763,
    "Treasure Storehouse - 1B Chest ID #52" : 764,
    "Treasure Storehouse - 1B Chest ID #53" : 765,
    "Treasure Storehouse - 1B Chest ID #54" : 766,
    "Treasure Storehouse - 1B Chest ID #55" : 767,
    # Treasure Storehouse - 2B
    "Treasure Storehouse - 2B Chest ID #19" : 768,
    "Treasure Storehouse - 2B Chest ID #20" : 769,
    "Treasure Storehouse - 2B Chest ID #21" : 770,
    "Treasure Storehouse - 2B Chest ID #22" : 771,
    "Treasure Storehouse - 2B Chest ID #63" : 772,
    # Underground River
    "Underground River Chest ID #100" : 773,
    "Underground River Chest ID #101" : 774,
    "Underground River Chest ID #213" : 775,
    "Underground River Chest ID #224" : 776,
    "Underground River Chest ID #231" : 777,
    "Underground River Chest ID #251" : 778,
    "Underground River Chest ID #72" : 779,
    "Underground River Chest ID #73" : 780,
    "Underground River Chest ID #76" : 781,
    "Underground River Chest ID #96" : 782,
    # Undersea Caverns
    "Undersea Caverns Chest ID #111" : 783,
    "Undersea Caverns Chest ID #120" : 784,
    "Undersea Caverns Chest ID #122" : 785,
    "Undersea Caverns Chest ID #128" : 786,
    "Undersea Caverns Chest ID #132" : 787,
    "Undersea Caverns Chest ID #159" : 788,
    "Undersea Caverns Chest ID #27" : 789,
    "Undersea Caverns Chest ID #29" : 790,
    "Undersea Caverns Chest ID #30" : 791,
    "Undersea Caverns Chest ID #31" : 792,
    "Undersea Caverns Chest ID #32" : 793,
    "Undersea Caverns Chest ID #33" : 794,
    # Upper Mecha Base - 1F
    "Upper Mecha Base - 1F Chest ID #72" : 795,
    "Upper Mecha Base - 1F Chest ID #73" : 796,
    # Upper Mecha Base - 2F
    "Upper Mecha Base - 2F Chest ID #21" : 797,
    "Upper Mecha Base - 2F Chest ID #22" : 798,
    "Upper Mecha Base - 2F Chest ID #23" : 799,
    # Upper Mecha Base - 3F
    "Upper Mecha Base - 3F Chest ID #69" : 800,
    "Upper Mecha Base - 3F Chest ID #70" : 801,
    "Upper Mecha Base - 3F Chest ID #71" : 802,
    # Upper Mecha Base - 4F
    "Upper Mecha Base - 4F Chest ID #29" : 803,
    "Upper Mecha Base - 4F Chest ID #30" : 804,
    # Upper Mecha Base - Top Floor
    "Upper Mecha Base - Top Floor Chest ID #13" : 805,
    # Wire Highlands
    "Wire Highlands Chest ID #11" : 806,
    "Wire Highlands Chest ID #12" : 807,
    "Wire Highlands Chest ID #32" : 808,
    "Wire Highlands Chest ID #33" : 809,
    "Wire Highlands Chest ID #34" : 810,
    # World Map
    "World Map Chest ID #225" : 811,
    "World Map Chest ID #226" : 812,
    "World Map Chest ID #227" : 813,
    "World Map Chest ID #228" : 814,
    "World Map Chest ID #230" : 815,
    "World Map Chest ID #232" : 816,
    "World Map Chest ID #233" : 817,
    "World Map Chest ID #234" : 818,
    "World Map Chest ID #235" : 819,
    "World Map Chest ID #237" : 820,
    "World Map Chest ID #238" : 821,
    "World Map Chest ID #239" : 822,
    "World Map Chest ID #240" : 823,
    "World Map Chest ID #241" : 824,
    "World Map Chest ID #245" : 825,
    "World Map Chest ID #246" : 826,
    "World Map Chest ID #247" : 827,
    "World Map Chest ID #248" : 828,
    "World Map Chest ID #250" : 829,
    "World Map Chest ID #253" : 830,
    "World Map Chest ID #254" : 831,
    "World Map Chest ID #256" : 832,
    "World Map Chest ID #258" : 833,
    "World Map Chest ID #261" : 834,
    "World Map Chest ID #262" : 835,
    "World Map Chest ID #263" : 836,
    "World Map Chest ID #265" : 837,
    "World Map Chest ID #266" : 838,
    "World Map Chest ID #267" : 839,
    "World Map Chest ID #269" : 840,
    "World Map Chest ID #271" : 841,
    "World Map Chest ID #272" : 842,
    "World Map Chest ID #274" : 843,
    "World Map Chest ID #275" : 844,
    "World Map Chest ID #278" : 845,
    "World Map Chest ID #279" : 846,
    "World Map Chest ID #280" : 847,
    "World Map Chest ID #281" : 848,
    "World Map Chest ID #282" : 849,
    "World Map Chest ID #283" : 850,
    "World Map Chest ID #284" : 851,
    "World Map Chest ID #285" : 852,
    "World Map Chest ID #286" : 853,
    "World Map Chest ID #287" : 854,
    "World Map Chest ID #288" : 855,
    "World Map Chest ID #289" : 856,
    "World Map Chest ID #290" : 857,
    "World Map Chest ID #291" : 858,
    "World Map Chest ID #292" : 859,
    "World Map Chest ID #293" : 860,
    "World Map Chest ID #294" : 861,
    "World Map Chest ID #295" : 862,
    "World Map Chest ID #296" : 863,
    "World Map Chest ID #297" : 864,
    "World Map Chest ID #298" : 865,
    "World Map Chest ID #299" : 866,
    "World Map Chest ID #300" : 867,
    "World Map Chest ID #301" : 868,
    "World Map Chest ID #305" : 869,
    "World Map Chest ID #306" : 870,
    "World Map Chest ID #307" : 871,
    "World Map Chest ID #308" : 872,
    "World Map Chest ID #309" : 873,
    "World Map Chest ID #311" : 874,
    "World Map Chest ID #313" : 875,
    "World Map Chest ID #317" : 876,
    "World Map Chest ID #318" : 877,
    "World Map Chest ID #319" : 878,
    "World Map Chest ID #321" : 879,
    "World Map Chest ID #322" : 880,
    "World Map Chest ID #323" : 881,
    "World Map Chest ID #331" : 882,
    "World Map Chest ID #332" : 883,
    "World Map Chest ID #334" : 884,
    "World Map Chest ID #335" : 885,
    "World Map Chest ID #337" : 886,
    "World Map Chest ID #338" : 887,
    "World Map Chest ID #340" : 888,
    "World Map Chest ID #341" : 889,
    "World Map Chest ID #342" : 890,
    "World Map Chest ID #343" : 891,
    "World Map Chest ID #344" : 892,
    "World Map Chest ID #345" : 893,
    "World Map Chest ID #346" : 894,
    "World Map Chest ID #347" : 895,
    "World Map Chest ID #348" : 896,
    "World Map Chest ID #349" : 897,
    "World Map Chest ID #350" : 898,
    "World Map Chest ID #351" : 899,
    "World Map Chest ID #352" : 900,
    "World Map Chest ID #353" : 901,
    "World Map Chest ID #356" : 902,
    "World Map Chest ID #358" : 903,
    "World Map Chest ID #359" : 904,
    "World Map Chest ID #361" : 905,
    "World Map Chest ID #390" : 906,
    "World Map Chest ID #391" : 907,
    "World Map Chest ID #392" : 908,
    "World Map Chest ID #393" : 909,
    "World Map Chest ID #394" : 910,
    "World Map Chest ID #395" : 911,
    "World Map Chest ID #396" : 912,
    "World Map Chest ID #397" : 913,
    "World Map Chest ID #398" : 914,
    "World Map Chest ID #399" : 915,
    "World Map Chest ID #400" : 916,
    "World Map Chest ID #401" : 917,
    "World Map Chest ID #402" : 918,
    "World Map Chest ID #403" : 919,
    "World Map Chest ID #404" : 920,
    "World Map Chest ID #405" : 921,
    "World Map Chest ID #406" : 922,
    "World Map Chest ID #407" : 923,
    "World Map Chest ID #408" : 924,
    "World Map Chest ID #409" : 925,
    "World Map Chest ID #410" : 926,
    "World Map Chest ID #411" : 927,
    "World Map Chest ID #412" : 928,
    "World Map Chest ID #413" : 929,
    "World Map Chest ID #414" : 930,
    "World Map Chest ID #415" : 931,
    "World Map Chest ID #416" : 932,
    "World Map Chest ID #417" : 933,
    "World Map Chest ID #418" : 934,
    "World Map Chest ID #419" : 935,
    "World Map Chest ID #420" : 936,
    "World Map Chest ID #421" : 937,
    "World Map Chest ID #422" : 938,
    "World Map Chest ID #423" : 939,
    "World Map Chest ID #424" : 940,
    "World Map Chest ID #425" : 941,
    "World Map Chest ID #426" : 942,

    ##############
    # warpsanity #
    ##############

    # Warp Points
    "Activate Warp Device - Alumaru Village" : 943,
    "Activate Warp Device - Ancient Factory" : 944,
    "Activate Warp Device - Ancient Hospital Ruins" : 945,
    "Activate Warp Device - Ancient Prison - Moat" : 946,
    "Activate Warp Device - Baroy Town" : 947,
    "Activate Warp Device - Devour Village" : 948,
    "Activate Warp Device - Drill Machine" : 949,
    "Activate Warp Device - Forest Camp" : 950,
    "Activate Warp Device - Forest of the Dead" : 951,
    "Activate Warp Device - Gul Mountains" : 952,
    "Activate Warp Device - Jibral Castle Town" : 953,
    "Activate Warp Device - Kelaso Village" : 954,
    "Activate Warp Device - Lago Village" : 955,
    "Activate Warp Device - Lal Mountains Camp" : 956,
    "Activate Warp Device - Laser Field" : 957,
    "Activate Warp Device - Mecha-Robo Cube" : 958,
    "Activate Warp Device - Mural Town" : 959,
    "Activate Warp Device - Noluta Village" : 960,
    "Activate Warp Device - Pachess Town" : 961,
    "Activate Warp Device - Primitive Cube" : 962,
    "Activate Warp Device - Primitive Cube - Cauldron Chamber" : 963,
    "Activate Warp Device - Sea Cube" : 964,
    "Activate Warp Device - Talta Village" : 965,
    # Warp Points
    "Defeat Winking Patroller Boss Reward 0" : 966,
    "Defeat Winking Patroller Boss Reward 1" : 967,
    "Defeat Winking Patroller Boss Reward 10" : 968,
    "Defeat Winking Patroller Boss Reward 11" : 969,
    "Defeat Winking Patroller Boss Reward 12" : 970,
    "Defeat Winking Patroller Boss Reward 13" : 971,
    "Defeat Winking Patroller Boss Reward 14" : 972,
    "Defeat Winking Patroller Boss Reward 15" : 973,
    "Defeat Winking Patroller Boss Reward 16" : 974,
    "Defeat Winking Patroller Boss Reward 17" : 975,
    "Defeat Winking Patroller Boss Reward 18" : 976,
    "Defeat Winking Patroller Boss Reward 19" : 977,
    "Defeat Winking Patroller Boss Reward 2" : 978,
    "Defeat Winking Patroller Boss Reward 20" : 979,
    "Defeat Winking Patroller Boss Reward 21" : 980,
    "Defeat Winking Patroller Boss Reward 22" : 981,
    "Defeat Winking Patroller Boss Reward 3" : 982,
    "Defeat Winking Patroller Boss Reward 4" : 983,
    "Defeat Winking Patroller Boss Reward 5" : 984,
    "Defeat Winking Patroller Boss Reward 6" : 985,
    "Defeat Winking Patroller Boss Reward 7" : 986,
    "Defeat Winking Patroller Boss Reward 8" : 987,
    "Defeat Winking Patroller Boss Reward 9" : 988,

    ###############
    # skillsanity #
    ###############

    # Class Assassin
    "Class Assassin - Rank 11" : 989,
    "Class Assassin - Rank 14" : 990,
    "Class Assassin - Rank 17" : 991,
    "Class Assassin - Rank 2" : 992,
    "Class Assassin - Rank 20" : 993,
    "Class Assassin - Rank 23" : 994,
    "Class Assassin - Rank 26" : 995,
    "Class Assassin - Rank 29" : 996,
    "Class Assassin - Rank 32" : 997,
    "Class Assassin - Rank 35" : 998,
    "Class Assassin - Rank 5" : 999,
    "Class Assassin - Rank 8" : 1000,
    # Class Barrier Magic
    "Class Barrier Magic - Rank 12" : 1001,
    "Class Barrier Magic - Rank 15" : 1002,
    "Class Barrier Magic - Rank 18" : 1003,
    "Class Barrier Magic - Rank 21" : 1004,
    "Class Barrier Magic - Rank 24" : 1005,
    "Class Barrier Magic - Rank 27" : 1006,
    "Class Barrier Magic - Rank 3" : 1007,
    "Class Barrier Magic - Rank 30" : 1008,
    "Class Barrier Magic - Rank 50" : 1009,
    "Class Barrier Magic - Rank 6" : 1010,
    "Class Barrier Magic - Rank 9" : 1011,
    # Class Black Magic
    "Class Black Magic - Rank 12" : 1012,
    "Class Black Magic - Rank 16" : 1013,
    "Class Black Magic - Rank 20" : 1014,
    "Class Black Magic - Rank 24" : 1015,
    "Class Black Magic - Rank 28" : 1016,
    "Class Black Magic - Rank 32" : 1017,
    "Class Black Magic - Rank 36" : 1018,
    "Class Black Magic - Rank 4" : 1019,
    "Class Black Magic - Rank 8" : 1020,
    # Class Generalist
    "Class Generalist - Rank 11" : 1021,
    "Class Generalist - Rank 15" : 1022,
    "Class Generalist - Rank 18" : 1023,
    "Class Generalist - Rank 22" : 1024,
    "Class Generalist - Rank 25" : 1025,
    "Class Generalist - Rank 29" : 1026,
    "Class Generalist - Rank 32" : 1027,
    "Class Generalist - Rank 36" : 1028,
    "Class Generalist - Rank 4" : 1029,
    "Class Generalist - Rank 8" : 1030,
    # Class Guardian
    "Class Guardian - Rank 12" : 1031,
    "Class Guardian - Rank 15" : 1032,
    "Class Guardian - Rank 18" : 1033,
    "Class Guardian - Rank 21" : 1034,
    "Class Guardian - Rank 24" : 1035,
    "Class Guardian - Rank 27" : 1036,
    "Class Guardian - Rank 3" : 1037,
    "Class Guardian - Rank 30" : 1038,
    "Class Guardian - Rank 33" : 1039,
    "Class Guardian - Rank 6" : 1040,
    "Class Guardian - Rank 9" : 1041,
    # Class Monk
    "Class Monk - Rank 10" : 1042,
    "Class Monk - Rank 13" : 1043,
    "Class Monk - Rank 16" : 1044,
    "Class Monk - Rank 19" : 1045,
    "Class Monk - Rank 22" : 1046,
    "Class Monk - Rank 25" : 1047,
    "Class Monk - Rank 28" : 1048,
    "Class Monk - Rank 31" : 1049,
    "Class Monk - Rank 4" : 1050,
    "Class Monk - Rank 7" : 1051,
    # Class Support Magic
    "Class Support Magic - Rank 11" : 1052,
    "Class Support Magic - Rank 15" : 1053,
    "Class Support Magic - Rank 19" : 1054,
    "Class Support Magic - Rank 23" : 1055,
    "Class Support Magic - Rank 27" : 1056,
    "Class Support Magic - Rank 3" : 1057,
    "Class Support Magic - Rank 31" : 1058,
    "Class Support Magic - Rank 35" : 1059,
    "Class Support Magic - Rank 7" : 1060,
    # Class Sword Master
    "Class Sword Master - Rank 11" : 1061,
    "Class Sword Master - Rank 14" : 1062,
    "Class Sword Master - Rank 17" : 1063,
    "Class Sword Master - Rank 2" : 1064,
    "Class Sword Master - Rank 20" : 1065,
    "Class Sword Master - Rank 23" : 1066,
    "Class Sword Master - Rank 26" : 1067,
    "Class Sword Master - Rank 29" : 1068,
    "Class Sword Master - Rank 32" : 1069,
    "Class Sword Master - Rank 5" : 1070,
    "Class Sword Master - Rank 8" : 1071,
    # Class White Magic
    "Class White Magic - Rank 12" : 1072,
    "Class White Magic - Rank 15" : 1073,
    "Class White Magic - Rank 18" : 1074,
    "Class White Magic - Rank 21" : 1075,
    "Class White Magic - Rank 24" : 1076,
    "Class White Magic - Rank 27" : 1077,
    "Class White Magic - Rank 3" : 1078,
    "Class White Magic - Rank 30" : 1079,
    "Class White Magic - Rank 33" : 1080,
    "Class White Magic - Rank 6" : 1081,
    "Class White Magic - Rank 9" : 1082,
    # Class Assassin - Jiro
    "Class Assassin - Jiro - Rank 11" : 1083,
    "Class Assassin - Jiro - Rank 14" : 1084,
    "Class Assassin - Jiro - Rank 17" : 1085,
    "Class Assassin - Jiro - Rank 2" : 1086,
    "Class Assassin - Jiro - Rank 20" : 1087,
    "Class Assassin - Jiro - Rank 23" : 1088,
    "Class Assassin - Jiro - Rank 26" : 1089,
    "Class Assassin - Jiro - Rank 29" : 1090,
    "Class Assassin - Jiro - Rank 32" : 1091,
    "Class Assassin - Jiro - Rank 35" : 1092,
    "Class Assassin - Jiro - Rank 5" : 1093,
    "Class Assassin - Jiro - Rank 8" : 1094,
    # Class Assassin - Kluke
    "Class Assassin - Kluke - Rank 11" : 1095,
    "Class Assassin - Kluke - Rank 14" : 1096,
    "Class Assassin - Kluke - Rank 17" : 1097,
    "Class Assassin - Kluke - Rank 2" : 1098,
    "Class Assassin - Kluke - Rank 20" : 1099,
    "Class Assassin - Kluke - Rank 23" : 1100,
    "Class Assassin - Kluke - Rank 26" : 1101,
    "Class Assassin - Kluke - Rank 29" : 1102,
    "Class Assassin - Kluke - Rank 32" : 1103,
    "Class Assassin - Kluke - Rank 35" : 1104,
    "Class Assassin - Kluke - Rank 5" : 1105,
    "Class Assassin - Kluke - Rank 8" : 1106,
    # Class Assassin - Marumaro
    "Class Assassin - Marumaro - Rank 11" : 1107,
    "Class Assassin - Marumaro - Rank 14" : 1108,
    "Class Assassin - Marumaro - Rank 17" : 1109,
    "Class Assassin - Marumaro - Rank 2" : 1110,
    "Class Assassin - Marumaro - Rank 20" : 1111,
    "Class Assassin - Marumaro - Rank 23" : 1112,
    "Class Assassin - Marumaro - Rank 26" : 1113,
    "Class Assassin - Marumaro - Rank 29" : 1114,
    "Class Assassin - Marumaro - Rank 32" : 1115,
    "Class Assassin - Marumaro - Rank 35" : 1116,
    "Class Assassin - Marumaro - Rank 5" : 1117,
    "Class Assassin - Marumaro - Rank 8" : 1118,
    # Class Assassin - Shu
    "Class Assassin - Shu - Rank 11" : 1119,
    "Class Assassin - Shu - Rank 14" : 1120,
    "Class Assassin - Shu - Rank 17" : 1121,
    "Class Assassin - Shu - Rank 2" : 1122,
    "Class Assassin - Shu - Rank 20" : 1123,
    "Class Assassin - Shu - Rank 23" : 1124,
    "Class Assassin - Shu - Rank 26" : 1125,
    "Class Assassin - Shu - Rank 29" : 1126,
    "Class Assassin - Shu - Rank 32" : 1127,
    "Class Assassin - Shu - Rank 35" : 1128,
    "Class Assassin - Shu - Rank 5" : 1129,
    "Class Assassin - Shu - Rank 8" : 1130,
    # Class Assassin - Zola
    "Class Assassin - Zola - Rank 11" : 1131,
    "Class Assassin - Zola - Rank 14" : 1132,
    "Class Assassin - Zola - Rank 17" : 1133,
    "Class Assassin - Zola - Rank 2" : 1134,
    "Class Assassin - Zola - Rank 20" : 1135,
    "Class Assassin - Zola - Rank 23" : 1136,
    "Class Assassin - Zola - Rank 26" : 1137,
    "Class Assassin - Zola - Rank 29" : 1138,
    "Class Assassin - Zola - Rank 32" : 1139,
    "Class Assassin - Zola - Rank 35" : 1140,
    "Class Assassin - Zola - Rank 5" : 1141,
    "Class Assassin - Zola - Rank 8" : 1142,
    # Class Barrier Magic - Jiro
    "Class Barrier Magic - Jiro - Rank 12" : 1143,
    "Class Barrier Magic - Jiro - Rank 15" : 1144,
    "Class Barrier Magic - Jiro - Rank 18" : 1145,
    "Class Barrier Magic - Jiro - Rank 21" : 1146,
    "Class Barrier Magic - Jiro - Rank 24" : 1147,
    "Class Barrier Magic - Jiro - Rank 27" : 1148,
    "Class Barrier Magic - Jiro - Rank 3" : 1149,
    "Class Barrier Magic - Jiro - Rank 30" : 1150,
    "Class Barrier Magic - Jiro - Rank 50" : 1151,
    "Class Barrier Magic - Jiro - Rank 6" : 1152,
    "Class Barrier Magic - Jiro - Rank 9" : 1153,
    # Class Barrier Magic - Kluke
    "Class Barrier Magic - Kluke - Rank 12" : 1154,
    "Class Barrier Magic - Kluke - Rank 15" : 1155,
    "Class Barrier Magic - Kluke - Rank 18" : 1156,
    "Class Barrier Magic - Kluke - Rank 21" : 1157,
    "Class Barrier Magic - Kluke - Rank 24" : 1158,
    "Class Barrier Magic - Kluke - Rank 27" : 1159,
    "Class Barrier Magic - Kluke - Rank 3" : 1160,
    "Class Barrier Magic - Kluke - Rank 30" : 1161,
    "Class Barrier Magic - Kluke - Rank 50" : 1162,
    "Class Barrier Magic - Kluke - Rank 6" : 1163,
    "Class Barrier Magic - Kluke - Rank 9" : 1164,
    # Class Barrier Magic - Marumaro
    "Class Barrier Magic - Marumaro - Rank 12" : 1165,
    "Class Barrier Magic - Marumaro - Rank 15" : 1166,
    "Class Barrier Magic - Marumaro - Rank 18" : 1167,
    "Class Barrier Magic - Marumaro - Rank 21" : 1168,
    "Class Barrier Magic - Marumaro - Rank 24" : 1169,
    "Class Barrier Magic - Marumaro - Rank 27" : 1170,
    "Class Barrier Magic - Marumaro - Rank 3" : 1171,
    "Class Barrier Magic - Marumaro - Rank 30" : 1172,
    "Class Barrier Magic - Marumaro - Rank 50" : 1173,
    "Class Barrier Magic - Marumaro - Rank 6" : 1174,
    "Class Barrier Magic - Marumaro - Rank 9" : 1175,
    # Class Barrier Magic - Shu
    "Class Barrier Magic - Shu - Rank 12" : 1176,
    "Class Barrier Magic - Shu - Rank 15" : 1177,
    "Class Barrier Magic - Shu - Rank 18" : 1178,
    "Class Barrier Magic - Shu - Rank 21" : 1179,
    "Class Barrier Magic - Shu - Rank 24" : 1180,
    "Class Barrier Magic - Shu - Rank 27" : 1181,
    "Class Barrier Magic - Shu - Rank 3" : 1182,
    "Class Barrier Magic - Shu - Rank 30" : 1183,
    "Class Barrier Magic - Shu - Rank 50" : 1184,
    "Class Barrier Magic - Shu - Rank 6" : 1185,
    "Class Barrier Magic - Shu - Rank 9" : 1186,
    # Class Barrier Magic - Zola
    "Class Barrier Magic - Zola - Rank 12" : 1187,
    "Class Barrier Magic - Zola - Rank 15" : 1188,
    "Class Barrier Magic - Zola - Rank 18" : 1189,
    "Class Barrier Magic - Zola - Rank 21" : 1190,
    "Class Barrier Magic - Zola - Rank 24" : 1191,
    "Class Barrier Magic - Zola - Rank 27" : 1192,
    "Class Barrier Magic - Zola - Rank 3" : 1193,
    "Class Barrier Magic - Zola - Rank 30" : 1194,
    "Class Barrier Magic - Zola - Rank 50" : 1195,
    "Class Barrier Magic - Zola - Rank 6" : 1196,
    "Class Barrier Magic - Zola - Rank 9" : 1197,
    # Class Black Magic - Jiro
    "Class Black Magic - Jiro - Rank 12" : 1198,
    "Class Black Magic - Jiro - Rank 16" : 1199,
    "Class Black Magic - Jiro - Rank 20" : 1200,
    "Class Black Magic - Jiro - Rank 24" : 1201,
    "Class Black Magic - Jiro - Rank 28" : 1202,
    "Class Black Magic - Jiro - Rank 32" : 1203,
    "Class Black Magic - Jiro - Rank 36" : 1204,
    "Class Black Magic - Jiro - Rank 4" : 1205,
    "Class Black Magic - Jiro - Rank 8" : 1206,
    # Class Black Magic - Kluke
    "Class Black Magic - Kluke - Rank 12" : 1207,
    "Class Black Magic - Kluke - Rank 16" : 1208,
    "Class Black Magic - Kluke - Rank 20" : 1209,
    "Class Black Magic - Kluke - Rank 24" : 1210,
    "Class Black Magic - Kluke - Rank 28" : 1211,
    "Class Black Magic - Kluke - Rank 32" : 1212,
    "Class Black Magic - Kluke - Rank 36" : 1213,
    "Class Black Magic - Kluke - Rank 4" : 1214,
    "Class Black Magic - Kluke - Rank 8" : 1215,
    # Class Black Magic - Marumaro
    "Class Black Magic - Marumaro - Rank 12" : 1216,
    "Class Black Magic - Marumaro - Rank 16" : 1217,
    "Class Black Magic - Marumaro - Rank 20" : 1218,
    "Class Black Magic - Marumaro - Rank 24" : 1219,
    "Class Black Magic - Marumaro - Rank 28" : 1220,
    "Class Black Magic - Marumaro - Rank 32" : 1221,
    "Class Black Magic - Marumaro - Rank 36" : 1222,
    "Class Black Magic - Marumaro - Rank 4" : 1223,
    "Class Black Magic - Marumaro - Rank 8" : 1224,
    # Class Black Magic - Shu
    "Class Black Magic - Shu - Rank 12" : 1225,
    "Class Black Magic - Shu - Rank 16" : 1226,
    "Class Black Magic - Shu - Rank 20" : 1227,
    "Class Black Magic - Shu - Rank 24" : 1228,
    "Class Black Magic - Shu - Rank 28" : 1229,
    "Class Black Magic - Shu - Rank 32" : 1230,
    "Class Black Magic - Shu - Rank 36" : 1231,
    "Class Black Magic - Shu - Rank 4" : 1232,
    "Class Black Magic - Shu - Rank 8" : 1233,
    # Class Black Magic - Zola
    "Class Black Magic - Zola - Rank 12" : 1234,
    "Class Black Magic - Zola - Rank 16" : 1235,
    "Class Black Magic - Zola - Rank 20" : 1236,
    "Class Black Magic - Zola - Rank 24" : 1237,
    "Class Black Magic - Zola - Rank 28" : 1238,
    "Class Black Magic - Zola - Rank 32" : 1239,
    "Class Black Magic - Zola - Rank 36" : 1240,
    "Class Black Magic - Zola - Rank 4" : 1241,
    "Class Black Magic - Zola - Rank 8" : 1242,
    # Class Generalist - Jiro
    "Class Generalist - Jiro - Rank 11" : 1243,
    "Class Generalist - Jiro - Rank 15" : 1244,
    "Class Generalist - Jiro - Rank 18" : 1245,
    "Class Generalist - Jiro - Rank 22" : 1246,
    "Class Generalist - Jiro - Rank 25" : 1247,
    "Class Generalist - Jiro - Rank 29" : 1248,
    "Class Generalist - Jiro - Rank 32" : 1249,
    "Class Generalist - Jiro - Rank 36" : 1250,
    "Class Generalist - Jiro - Rank 4" : 1251,
    "Class Generalist - Jiro - Rank 8" : 1252,
    # Class Generalist - Kluke
    "Class Generalist - Kluke - Rank 11" : 1253,
    "Class Generalist - Kluke - Rank 15" : 1254,
    "Class Generalist - Kluke - Rank 18" : 1255,
    "Class Generalist - Kluke - Rank 22" : 1256,
    "Class Generalist - Kluke - Rank 25" : 1257,
    "Class Generalist - Kluke - Rank 29" : 1258,
    "Class Generalist - Kluke - Rank 32" : 1259,
    "Class Generalist - Kluke - Rank 36" : 1260,
    "Class Generalist - Kluke - Rank 4" : 1261,
    "Class Generalist - Kluke - Rank 8" : 1262,
    # Class Generalist - Marumaro
    "Class Generalist - Marumaro - Rank 11" : 1263,
    "Class Generalist - Marumaro - Rank 15" : 1264,
    "Class Generalist - Marumaro - Rank 18" : 1265,
    "Class Generalist - Marumaro - Rank 22" : 1266,
    "Class Generalist - Marumaro - Rank 25" : 1267,
    "Class Generalist - Marumaro - Rank 29" : 1268,
    "Class Generalist - Marumaro - Rank 32" : 1269,
    "Class Generalist - Marumaro - Rank 36" : 1270,
    "Class Generalist - Marumaro - Rank 4" : 1271,
    "Class Generalist - Marumaro - Rank 8" : 1272,
    # Class Generalist - Shu
    "Class Generalist - Shu - Rank 11" : 1273,
    "Class Generalist - Shu - Rank 15" : 1274,
    "Class Generalist - Shu - Rank 18" : 1275,
    "Class Generalist - Shu - Rank 22" : 1276,
    "Class Generalist - Shu - Rank 25" : 1277,
    "Class Generalist - Shu - Rank 29" : 1278,
    "Class Generalist - Shu - Rank 32" : 1279,
    "Class Generalist - Shu - Rank 36" : 1280,
    "Class Generalist - Shu - Rank 4" : 1281,
    "Class Generalist - Shu - Rank 8" : 1282,
    # Class Generalist - Zola
    "Class Generalist - Zola - Rank 11" : 1283,
    "Class Generalist - Zola - Rank 15" : 1284,
    "Class Generalist - Zola - Rank 18" : 1285,
    "Class Generalist - Zola - Rank 22" : 1286,
    "Class Generalist - Zola - Rank 25" : 1287,
    "Class Generalist - Zola - Rank 29" : 1288,
    "Class Generalist - Zola - Rank 32" : 1289,
    "Class Generalist - Zola - Rank 36" : 1290,
    "Class Generalist - Zola - Rank 4" : 1291,
    "Class Generalist - Zola - Rank 8" : 1292,
    # Class Guardian - Jiro
    "Class Guardian - Jiro - Rank 12" : 1293,
    "Class Guardian - Jiro - Rank 15" : 1294,
    "Class Guardian - Jiro - Rank 18" : 1295,
    "Class Guardian - Jiro - Rank 21" : 1296,
    "Class Guardian - Jiro - Rank 24" : 1297,
    "Class Guardian - Jiro - Rank 27" : 1298,
    "Class Guardian - Jiro - Rank 3" : 1299,
    "Class Guardian - Jiro - Rank 30" : 1300,
    "Class Guardian - Jiro - Rank 33" : 1301,
    "Class Guardian - Jiro - Rank 6" : 1302,
    "Class Guardian - Jiro - Rank 9" : 1303,
    # Class Guardian - Kluke
    "Class Guardian - Kluke - Rank 12" : 1304,
    "Class Guardian - Kluke - Rank 15" : 1305,
    "Class Guardian - Kluke - Rank 18" : 1306,
    "Class Guardian - Kluke - Rank 21" : 1307,
    "Class Guardian - Kluke - Rank 24" : 1308,
    "Class Guardian - Kluke - Rank 27" : 1309,
    "Class Guardian - Kluke - Rank 3" : 1310,
    "Class Guardian - Kluke - Rank 30" : 1311,
    "Class Guardian - Kluke - Rank 33" : 1312,
    "Class Guardian - Kluke - Rank 6" : 1313,
    "Class Guardian - Kluke - Rank 9" : 1314,
    # Class Guardian - Marumaro
    "Class Guardian - Marumaro - Rank 12" : 1315,
    "Class Guardian - Marumaro - Rank 15" : 1316,
    "Class Guardian - Marumaro - Rank 18" : 1317,
    "Class Guardian - Marumaro - Rank 21" : 1318,
    "Class Guardian - Marumaro - Rank 24" : 1319,
    "Class Guardian - Marumaro - Rank 27" : 1320,
    "Class Guardian - Marumaro - Rank 3" : 1321,
    "Class Guardian - Marumaro - Rank 30" : 1322,
    "Class Guardian - Marumaro - Rank 33" : 1323,
    "Class Guardian - Marumaro - Rank 6" : 1324,
    "Class Guardian - Marumaro - Rank 9" : 1325,
    # Class Guardian - Shu
    "Class Guardian - Shu - Rank 12" : 1326,
    "Class Guardian - Shu - Rank 15" : 1327,
    "Class Guardian - Shu - Rank 18" : 1328,
    "Class Guardian - Shu - Rank 21" : 1329,
    "Class Guardian - Shu - Rank 24" : 1330,
    "Class Guardian - Shu - Rank 27" : 1331,
    "Class Guardian - Shu - Rank 3" : 1332,
    "Class Guardian - Shu - Rank 30" : 1333,
    "Class Guardian - Shu - Rank 33" : 1334,
    "Class Guardian - Shu - Rank 6" : 1335,
    "Class Guardian - Shu - Rank 9" : 1336,
    # Class Guardian - Zola
    "Class Guardian - Zola - Rank 12" : 1337,
    "Class Guardian - Zola - Rank 15" : 1338,
    "Class Guardian - Zola - Rank 18" : 1339,
    "Class Guardian - Zola - Rank 21" : 1340,
    "Class Guardian - Zola - Rank 24" : 1341,
    "Class Guardian - Zola - Rank 27" : 1342,
    "Class Guardian - Zola - Rank 3" : 1343,
    "Class Guardian - Zola - Rank 30" : 1344,
    "Class Guardian - Zola - Rank 33" : 1345,
    "Class Guardian - Zola - Rank 6" : 1346,
    "Class Guardian - Zola - Rank 9" : 1347,
    # Class Monk - Jiro
    "Class Monk - Jiro - Rank 10" : 1348,
    "Class Monk - Jiro - Rank 13" : 1349,
    "Class Monk - Jiro - Rank 16" : 1350,
    "Class Monk - Jiro - Rank 19" : 1351,
    "Class Monk - Jiro - Rank 22" : 1352,
    "Class Monk - Jiro - Rank 25" : 1353,
    "Class Monk - Jiro - Rank 28" : 1354,
    "Class Monk - Jiro - Rank 31" : 1355,
    "Class Monk - Jiro - Rank 4" : 1356,
    "Class Monk - Jiro - Rank 7" : 1357,
    # Class Monk - Kluke
    "Class Monk - Kluke - Rank 10" : 1358,
    "Class Monk - Kluke - Rank 13" : 1359,
    "Class Monk - Kluke - Rank 16" : 1360,
    "Class Monk - Kluke - Rank 19" : 1361,
    "Class Monk - Kluke - Rank 22" : 1362,
    "Class Monk - Kluke - Rank 25" : 1363,
    "Class Monk - Kluke - Rank 28" : 1364,
    "Class Monk - Kluke - Rank 31" : 1365,
    "Class Monk - Kluke - Rank 4" : 1366,
    "Class Monk - Kluke - Rank 7" : 1367,
    # Class Monk - Marumaro
    "Class Monk - Marumaro - Rank 10" : 1368,
    "Class Monk - Marumaro - Rank 13" : 1369,
    "Class Monk - Marumaro - Rank 16" : 1370,
    "Class Monk - Marumaro - Rank 19" : 1371,
    "Class Monk - Marumaro - Rank 22" : 1372,
    "Class Monk - Marumaro - Rank 25" : 1373,
    "Class Monk - Marumaro - Rank 28" : 1374,
    "Class Monk - Marumaro - Rank 31" : 1375,
    "Class Monk - Marumaro - Rank 4" : 1376,
    "Class Monk - Marumaro - Rank 7" : 1377,
    # Class Monk - Shu
    "Class Monk - Shu - Rank 10" : 1378,
    "Class Monk - Shu - Rank 13" : 1379,
    "Class Monk - Shu - Rank 16" : 1380,
    "Class Monk - Shu - Rank 19" : 1381,
    "Class Monk - Shu - Rank 22" : 1382,
    "Class Monk - Shu - Rank 25" : 1383,
    "Class Monk - Shu - Rank 28" : 1384,
    "Class Monk - Shu - Rank 31" : 1385,
    "Class Monk - Shu - Rank 4" : 1386,
    "Class Monk - Shu - Rank 7" : 1387,
    # Class Monk - Zola
    "Class Monk - Zola - Rank 10" : 1388,
    "Class Monk - Zola - Rank 13" : 1389,
    "Class Monk - Zola - Rank 16" : 1390,
    "Class Monk - Zola - Rank 19" : 1391,
    "Class Monk - Zola - Rank 22" : 1392,
    "Class Monk - Zola - Rank 25" : 1393,
    "Class Monk - Zola - Rank 28" : 1394,
    "Class Monk - Zola - Rank 31" : 1395,
    "Class Monk - Zola - Rank 4" : 1396,
    "Class Monk - Zola - Rank 7" : 1397,
    # Class Support Magic - Jiro
    "Class Support Magic - Jiro - Rank 11" : 1398,
    "Class Support Magic - Jiro - Rank 15" : 1399,
    "Class Support Magic - Jiro - Rank 19" : 1400,
    "Class Support Magic - Jiro - Rank 23" : 1401,
    "Class Support Magic - Jiro - Rank 27" : 1402,
    "Class Support Magic - Jiro - Rank 3" : 1403,
    "Class Support Magic - Jiro - Rank 31" : 1404,
    "Class Support Magic - Jiro - Rank 35" : 1405,
    "Class Support Magic - Jiro - Rank 7" : 1406,
    # Class Support Magic - Kluke
    "Class Support Magic - Kluke - Rank 11" : 1407,
    "Class Support Magic - Kluke - Rank 15" : 1408,
    "Class Support Magic - Kluke - Rank 19" : 1409,
    "Class Support Magic - Kluke - Rank 23" : 1410,
    "Class Support Magic - Kluke - Rank 27" : 1411,
    "Class Support Magic - Kluke - Rank 3" : 1412,
    "Class Support Magic - Kluke - Rank 31" : 1413,
    "Class Support Magic - Kluke - Rank 35" : 1414,
    "Class Support Magic - Kluke - Rank 7" : 1415,
    # Class Support Magic - Marumaro
    "Class Support Magic - Marumaro - Rank 11" : 1416,
    "Class Support Magic - Marumaro - Rank 15" : 1417,
    "Class Support Magic - Marumaro - Rank 19" : 1418,
    "Class Support Magic - Marumaro - Rank 23" : 1419,
    "Class Support Magic - Marumaro - Rank 27" : 1420,
    "Class Support Magic - Marumaro - Rank 3" : 1421,
    "Class Support Magic - Marumaro - Rank 31" : 1422,
    "Class Support Magic - Marumaro - Rank 35" : 1423,
    "Class Support Magic - Marumaro - Rank 7" : 1424,
    # Class Support Magic - Shu
    "Class Support Magic - Shu - Rank 11" : 1425,
    "Class Support Magic - Shu - Rank 15" : 1426,
    "Class Support Magic - Shu - Rank 19" : 1427,
    "Class Support Magic - Shu - Rank 23" : 1428,
    "Class Support Magic - Shu - Rank 27" : 1429,
    "Class Support Magic - Shu - Rank 3" : 1430,
    "Class Support Magic - Shu - Rank 31" : 1431,
    "Class Support Magic - Shu - Rank 35" : 1432,
    "Class Support Magic - Shu - Rank 7" : 1433,
    # Class Support Magic - Zola
    "Class Support Magic - Zola - Rank 11" : 1434,
    "Class Support Magic - Zola - Rank 15" : 1435,
    "Class Support Magic - Zola - Rank 19" : 1436,
    "Class Support Magic - Zola - Rank 23" : 1437,
    "Class Support Magic - Zola - Rank 27" : 1438,
    "Class Support Magic - Zola - Rank 3" : 1439,
    "Class Support Magic - Zola - Rank 31" : 1440,
    "Class Support Magic - Zola - Rank 35" : 1441,
    "Class Support Magic - Zola - Rank 7" : 1442,
    # Class Sword Master - Jiro
    "Class Sword Master - Jiro - Rank 11" : 1443,
    "Class Sword Master - Jiro - Rank 14" : 1444,
    "Class Sword Master - Jiro - Rank 17" : 1445,
    "Class Sword Master - Jiro - Rank 2" : 1446,
    "Class Sword Master - Jiro - Rank 20" : 1447,
    "Class Sword Master - Jiro - Rank 23" : 1448,
    "Class Sword Master - Jiro - Rank 26" : 1449,
    "Class Sword Master - Jiro - Rank 29" : 1450,
    "Class Sword Master - Jiro - Rank 32" : 1451,
    "Class Sword Master - Jiro - Rank 5" : 1452,
    "Class Sword Master - Jiro - Rank 8" : 1453,
    # Class Sword Master - Kluke
    "Class Sword Master - Kluke - Rank 11" : 1454,
    "Class Sword Master - Kluke - Rank 14" : 1455,
    "Class Sword Master - Kluke - Rank 17" : 1456,
    "Class Sword Master - Kluke - Rank 2" : 1457,
    "Class Sword Master - Kluke - Rank 20" : 1458,
    "Class Sword Master - Kluke - Rank 23" : 1459,
    "Class Sword Master - Kluke - Rank 26" : 1460,
    "Class Sword Master - Kluke - Rank 29" : 1461,
    "Class Sword Master - Kluke - Rank 32" : 1462,
    "Class Sword Master - Kluke - Rank 5" : 1463,
    "Class Sword Master - Kluke - Rank 8" : 1464,
    # Class Sword Master - Marumaro
    "Class Sword Master - Marumaro - Rank 11" : 1465,
    "Class Sword Master - Marumaro - Rank 14" : 1466,
    "Class Sword Master - Marumaro - Rank 17" : 1467,
    "Class Sword Master - Marumaro - Rank 2" : 1468,
    "Class Sword Master - Marumaro - Rank 20" : 1469,
    "Class Sword Master - Marumaro - Rank 23" : 1470,
    "Class Sword Master - Marumaro - Rank 26" : 1471,
    "Class Sword Master - Marumaro - Rank 29" : 1472,
    "Class Sword Master - Marumaro - Rank 32" : 1473,
    "Class Sword Master - Marumaro - Rank 5" : 1474,
    "Class Sword Master - Marumaro - Rank 8" : 1475,
    # Class Sword Master - Shu
    "Class Sword Master - Shu - Rank 11" : 1476,
    "Class Sword Master - Shu - Rank 14" : 1477,
    "Class Sword Master - Shu - Rank 17" : 1478,
    "Class Sword Master - Shu - Rank 2" : 1479,
    "Class Sword Master - Shu - Rank 20" : 1480,
    "Class Sword Master - Shu - Rank 23" : 1481,
    "Class Sword Master - Shu - Rank 26" : 1482,
    "Class Sword Master - Shu - Rank 29" : 1483,
    "Class Sword Master - Shu - Rank 32" : 1484,
    "Class Sword Master - Shu - Rank 5" : 1485,
    "Class Sword Master - Shu - Rank 8" : 1486,
    # Class Sword Master - Zola
    "Class Sword Master - Zola - Rank 11" : 1487,
    "Class Sword Master - Zola - Rank 14" : 1488,
    "Class Sword Master - Zola - Rank 17" : 1489,
    "Class Sword Master - Zola - Rank 2" : 1490,
    "Class Sword Master - Zola - Rank 20" : 1491,
    "Class Sword Master - Zola - Rank 23" : 1492,
    "Class Sword Master - Zola - Rank 26" : 1493,
    "Class Sword Master - Zola - Rank 29" : 1494,
    "Class Sword Master - Zola - Rank 32" : 1495,
    "Class Sword Master - Zola - Rank 5" : 1496,
    "Class Sword Master - Zola - Rank 8" : 1497,
    # Class White Magic - Jiro
    "Class White Magic - Jiro - Rank 12" : 1498,
    "Class White Magic - Jiro - Rank 15" : 1499,
    "Class White Magic - Jiro - Rank 18" : 1500,
    "Class White Magic - Jiro - Rank 21" : 1501,
    "Class White Magic - Jiro - Rank 24" : 1502,
    "Class White Magic - Jiro - Rank 27" : 1503,
    "Class White Magic - Jiro - Rank 3" : 1504,
    "Class White Magic - Jiro - Rank 30" : 1505,
    "Class White Magic - Jiro - Rank 33" : 1506,
    "Class White Magic - Jiro - Rank 6" : 1507,
    "Class White Magic - Jiro - Rank 9" : 1508,
    # Class White Magic - Kluke
    "Class White Magic - Kluke - Rank 12" : 1509,
    "Class White Magic - Kluke - Rank 15" : 1510,
    "Class White Magic - Kluke - Rank 18" : 1511,
    "Class White Magic - Kluke - Rank 21" : 1512,
    "Class White Magic - Kluke - Rank 24" : 1513,
    "Class White Magic - Kluke - Rank 27" : 1514,
    "Class White Magic - Kluke - Rank 3" : 1515,
    "Class White Magic - Kluke - Rank 30" : 1516,
    "Class White Magic - Kluke - Rank 33" : 1517,
    "Class White Magic - Kluke - Rank 6" : 1518,
    "Class White Magic - Kluke - Rank 9" : 1519,
    # Class White Magic - Marumaro
    "Class White Magic - Marumaro - Rank 12" : 1520,
    "Class White Magic - Marumaro - Rank 15" : 1521,
    "Class White Magic - Marumaro - Rank 18" : 1522,
    "Class White Magic - Marumaro - Rank 21" : 1523,
    "Class White Magic - Marumaro - Rank 24" : 1524,
    "Class White Magic - Marumaro - Rank 27" : 1525,
    "Class White Magic - Marumaro - Rank 3" : 1526,
    "Class White Magic - Marumaro - Rank 30" : 1527,
    "Class White Magic - Marumaro - Rank 33" : 1528,
    "Class White Magic - Marumaro - Rank 6" : 1529,
    "Class White Magic - Marumaro - Rank 9" : 1530,
    # Class White Magic - Shu
    "Class White Magic - Shu - Rank 12" : 1531,
    "Class White Magic - Shu - Rank 15" : 1532,
    "Class White Magic - Shu - Rank 18" : 1533,
    "Class White Magic - Shu - Rank 21" : 1534,
    "Class White Magic - Shu - Rank 24" : 1535,
    "Class White Magic - Shu - Rank 27" : 1536,
    "Class White Magic - Shu - Rank 3" : 1537,
    "Class White Magic - Shu - Rank 30" : 1538,
    "Class White Magic - Shu - Rank 33" : 1539,
    "Class White Magic - Shu - Rank 6" : 1540,
    "Class White Magic - Shu - Rank 9" : 1541,
    # Class White Magic - Zola
    "Class White Magic - Zola - Rank 12" : 1542,
    "Class White Magic - Zola - Rank 15" : 1543,
    "Class White Magic - Zola - Rank 18" : 1544,
    "Class White Magic - Zola - Rank 21" : 1545,
    "Class White Magic - Zola - Rank 24" : 1546,
    "Class White Magic - Zola - Rank 27" : 1547,
    "Class White Magic - Zola - Rank 3" : 1548,
    "Class White Magic - Zola - Rank 30" : 1549,
    "Class White Magic - Zola - Rank 33" : 1550,
    "Class White Magic - Zola - Rank 6" : 1551,
    "Class White Magic - Zola - Rank 9" : 1552,
}

class BlueDragonLocation(Location):
    game = "Blue Dragon"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: BlueDragonWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: BlueDragonWorld) -> None:

    if world.options.chestsanity == "true":
        map_ur = world.get_region("Underground River")
        map_ff_1f = world.get_region("Flying Fortress - 1F")
        map_mcs = world.get_region("Mechat Crash Site")
        map_lv_mh_1f = world.get_region("Lago Village - Marumaro's House - 1F")
        map_jct_bt_bo = world.get_region("Jibral Castle Town - Bell Tower - Bodyguard's Office")
        map_jc_1fgh_bwq = world.get_region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters")
        map_av_i_2f = world.get_region("Alumaru Village - Inn - 2F")
        map_bt_mr = world.get_region("Baroy Town - Maintenance Room")
        map_ahr_h = world.get_region("Ancient Hospital Ruins - Hall")
        map_jc_1fgh_mosh = world.get_region("Jibral Castle - 1F Great Hall - Minister of State's Hall")
        map_ar = world.get_region("Aurora Ruins")
        map_nv_fh = world.get_region("Noluta Village - Frado's House")
        map_pt_u = world.get_region("Pachess Town - Underground")
        map_av = world.get_region("Alumaru Village")
        map_stc_lm = world.get_region("Sheep Tribe Camp - Lal Mountains")
        map_mv_e = world.get_region("Mural Valley - East")
        map_lv_th = world.get_region("Lago Village - Town Hall")
        map_hdr = world.get_region("Head Doctor's Room")
        map_nf_1fh = world.get_region("Nene's Fortress - 1F Hallway")
        map_jc_1fgh_kq = world.get_region("Jibral Castle - 1F Great Hall - King's Quarters")
        map_ahr_1f = world.get_region("Ancient Hospital Ruins - 1F")
        map_tv_ph = world.get_region("Talta Village - Private House")
        map_ar_c = world.get_region("Ancient Ruins - Caverns")
        map_umb_1f = world.get_region("Upper Mecha Base - 1F")
        map_umb_tf = world.get_region("Upper Mecha Base - Top Floor")
        map_av_sfh = world.get_region("Alumaru Village - Sura-Sura's Friend's House")
        map_ts = world.get_region("Treasure Storehouse")
        map_nv = world.get_region("Noluta Village")
        map_pt_i = world.get_region("Pachess Town - Inn")
        map_dv_i = world.get_region("Devour Village - Inn")
        map_jc_ic = world.get_region("Jibral Castle - Inner Courtyard")
        map_jc_1fgh_l = world.get_region("Jibral Castle - 1F Great Hall - Lounge")
        map_lv = world.get_region("Lago Village")
        map_pc_l2 = world.get_region("Primitive Cube - Level 2")
        map_ahr_3f = world.get_region("Ancient Hospital Ruins - 3F")
        map_ff = world.get_region("Flying Fortress")
        map_tv = world.get_region("Talta Village")
        map_tvc = world.get_region("Talta Village Camp")
        map_sc_da = world.get_region("Sea Cube - Deepest Area")
        map_kv = world.get_region("Kelaso Village")
        map_dm_1f = world.get_region("Drill Machine - 1F")
        map_bt_hnt = world.get_region("Baroy Town - House Near Temple")
        map_dm_2f = world.get_region("Drill Machine - 2F")
        map_uc = world.get_region("Undersea Caverns")
        map_umb_3f = world.get_region("Upper Mecha Base - 3F")
        map_dv = world.get_region("Devour Village")
        map_bt_i_2f = world.get_region("Baroy Town - Inn - 2F")
        map_bt = world.get_region("Baroy Town")
        map_nf_4fh = world.get_region("Nene's Fortress - 4F Hallway")
        map_kv_u = world.get_region("Kelaso Village - Underground")
        map_pt_eh = world.get_region("Pachess Town - Elder's House")
        map_df = world.get_region("Devour Forest")
        map_lv_vch_b = world.get_region("Lago Village - Village Chief's House - Basement")
        map_pt_bfh = world.get_region("Pachess Town - Big Family's House")
        map_jct_i_2f = world.get_region("Jibral Castle Town - Inn - 2F")
        map_kv_fh = world.get_region("Kelaso Village - Feenu's House")
        map_mb_1f = world.get_region("Mecha Base - 1F")
        map_jc_1fgh_gq = world.get_region("Jibral Castle - 1F Great Hall - Guest Quarters")
        map_mb_4f = world.get_region("Mecha Base - 4F")
        map_pc_l1 = world.get_region("Primitive Cube - Level 1")
        map_gm = world.get_region("Gul Mountains")
        map_jc_1fgh_zq = world.get_region("Jibral Castle - 1F Great Hall - Zola's Quarters")
        map_fotd = world.get_region("Forest of the Dead")
        map_mb_3f = world.get_region("Mecha Base - 3F")
        map_ts_1b = world.get_region("Treasure Storehouse - 1B")
        map_sc_l3 = world.get_region("Sea Cube - Level 3")
        map_dv_olh_1f = world.get_region("Devour Village - Old Lady's House - 1F")
        map_pc_cc = world.get_region("Primitive Cube - Cauldron Chamber")
        map_nf_3fh = world.get_region("Nene's Fortress - 3F Hallway")
        map_mt = world.get_region("Mural Town")
        map_ahr_ur = world.get_region("Ancient Hospital Ruins - Urn Room")
        map_sc_h = world.get_region("Sea Cube - Hall")
        map_stc_w = world.get_region("Sheep Tribe Camp - Wilderness")
        map_kv_i = world.get_region("Kelaso Village - Inn")
        map_tv_jh_2f = world.get_region("Talta Village - Jiro's House - 2F")
        map_mv_w = world.get_region("Mural Valley - West")
        map_ef_c = world.get_region("Exile Forest - Caverns")
        map_dv_olh_2f = world.get_region("Devour Village - Old Lady's House - 2F")
        map_bt_rg = world.get_region("Baroy Town - Rebuilding Garage")
        map_pt_ph = world.get_region("Pachess Town - Pacifist's House")
        map_lw_e = world.get_region("Lot Wilderness - East")
        map_ahr_2f = world.get_region("Ancient Hospital Ruins - 2F")
        map_tv_kh_1f = world.get_region("Talta Village - Kluke's House - 1F")
        map_rtj = world.get_region("Road to Jibral")
        map_bt_wr_1f = world.get_region("Baroy Town - Waiting Room - 1F")
        map_jct_bt_cj = world.get_region("Jibral Castle Town - Bell Tower - Cafe Jibral")
        map_jct_bt_i_1f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 1F")
        map_pc = world.get_region("Primitive Cube")
        map_bt_gr = world.get_region("Baroy Town - Gate Room")
        map_jct_bt_sr = world.get_region("Jibral Castle Town - Bell Tower - Shady Room")
        map_jc_1fgh = world.get_region("Jibral Castle - 1F Great Hall")
        map_lv_ph_1f = world.get_region("Lago Village - Plant-Lover's House - 1F")
        map_jc_bh = world.get_region("Jibral Castle - Basement Hallway")
        map_bt_tb = world.get_region("Baroy Town - Temple Basement")
        map_pt_mbh = world.get_region("Pachess Town - Mr. Bederay's House")
        map_nv_omh = world.get_region("Noluta Village - Old Man's House")
        map_lf = world.get_region("Laser Field")
        map_bt_wr_2f = world.get_region("Baroy Town - Waiting Room - 2F")
        map_dv_ph = world.get_region("Devour Village - Private House")
        map_nv_saas = world.get_region("Noluta Village - Spell and Accessory Shop")
        map_mrc = world.get_region("Mecha Robo Cube")
        map_jct_cg = world.get_region("Jibral Castle Town - Castle Gate")
        map_af = world.get_region("Ancient Factory")
        map_tv_i = world.get_region("Talta Village - Inn")
        map_mb_tf = world.get_region("Mecha Base - Top Floor")
        map_nf_5fh = world.get_region("Nene's Fortress - 5F Hallway")
        map_jc_1fgh_k = world.get_region("Jibral Castle - 1F Great Hall - Kitchen")
        map_jct_bt_hbtf = world.get_region("Jibral Castle Town - Bell Tower - House by the Fountain")
        map_tv_sh = world.get_region("Talta Village - Shu's House")
        map_wm = world.get_region("World Map")
        map_umb_4f = world.get_region("Upper Mecha Base - 4F")
        map_jct_bt_i_2f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 2F")
        map_bt_hbgs = world.get_region("Baroy Town - House by General Store")
        map_jct_bt_is = world.get_region("Jibral Castle Town - Bell Tower - Item Shop")
        map_tv_is = world.get_region("Talta Village - Item Shop")
        map_ff_2f = world.get_region("Flying Fortress - 2F")
        map_lv_omh = world.get_region("Lago Village - Old Man's House")
        map_nv_i = world.get_region("Noluta Village - Inn")
        map_nf_2fh = world.get_region("Nene's Fortress - 2F Hallway")
        map_jc_1fgh_swq = world.get_region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters")
        map_wh = world.get_region("Wire Highlands")
        map_stc_f = world.get_region("Sheep Tribe Camp - Forest")
        map_dv_ph_vo = world.get_region("Devour Village - Private House - Village Outskirts")
        map_jct_bt_vw = world.get_region("Jibral Castle Town - Bell Tower - Vase Workshop")
        map_ahr_e = world.get_region("Ancient Hospital Ruins - Entrance")
        map_jc_1fgh_smh = world.get_region("Jibral Castle - 1F Great Hall - Senior Minister's Hall")
        map_sc_l1 = world.get_region("Sea Cube - Level 1")
        map_tv_jh_1f = world.get_region("Talta Village - Jiro's House - 1F")
        map_umb_2f = world.get_region("Upper Mecha Base - 2F")
        map_av_sh = world.get_region("Alumaru Village - Scholar's House")
        map_ar_f = world.get_region("Ancient Ruins - Forest")
        map_jct = world.get_region("Jibral Castle Town")
        map_sc_l2 = world.get_region("Sea Cube - Level 2")
        map_jc_1fgh_eel = world.get_region("Jibral Castle - 1F Great Hall - Eternal Engine Lab")
        map_bt_cr = world.get_region("Baroy Town - Control Room")
        map_ts_2b = world.get_region("Treasure Storehouse - 2B")
        map_mb_2f = world.get_region("Mecha Base - 2F")
        map_pt_lfh = world.get_region("Pachess Town - Large Family's House")
        map_jct_bt_saas = world.get_region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop")
        map_jct_bt = world.get_region("Jibral Castle Town - Bell Tower")
        map_ap_m = world.get_region("Ancient Prison - Moat")
        map_pt = world.get_region("Pachess Town")
        map_kv_kl = world.get_region("Kelaso Village - Kelaso Lodge")
        map_nv_is = world.get_region("Noluta Village - Item Shop")
        map_lw_w = world.get_region("Lot Wilderness - West")

        map_tv.add_locations(get_location_names_with_ids([
            "Talta Village Chest ID #111",
            "Talta Village Chest ID #112",
            "Talta Village Chest ID #113",
            "Talta Village Chest ID #114",
            "Talta Village Chest ID #115",
            "Talta Village Chest ID #26",
            "Talta Village Chest ID #51",
            "Talta Village Chest ID #52",
            "Talta Village Chest ID #53",
            "Talta Village Chest ID #54",
            "Talta Village Chest ID #55",
            "Talta Village Chest ID #58",
            "Talta Village Chest ID #70",
            "Talta Village Chest ID #71",
            "Talta Village Chest ID #73",
            "Talta Village Chest ID #74",
            "Talta Village Chest ID #75",
            "Talta Village Chest ID #76",
            "Talta Village Chest ID #77",
            "Talta Village Chest ID #78",
            "Talta Village Chest ID #79",
            "Talta Village Chest ID #89",
            "Talta Village Chest ID #96",
        ]))
        map_stc_w.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Wilderness Chest ID #24",
            "Sheep Tribe Camp - Wilderness Chest ID #45",
            "Sheep Tribe Camp - Wilderness Chest ID #52",
            "Sheep Tribe Camp - Wilderness Chest ID #55",
            "Sheep Tribe Camp - Wilderness Chest ID #56",
            "Sheep Tribe Camp - Wilderness Chest ID #61",
        ]))
        map_lv.add_locations(get_location_names_with_ids([
            "Lago Village Chest ID #115",
            "Lago Village Chest ID #154",
            "Lago Village Chest ID #155",
            "Lago Village Chest ID #156",
            "Lago Village Chest ID #157",
            "Lago Village Chest ID #158",
            "Lago Village Chest ID #159",
            "Lago Village Chest ID #160",
            "Lago Village Chest ID #172",
        ]))
        map_stc_f.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Forest Chest ID #44",
            "Sheep Tribe Camp - Forest Chest ID #45",
            "Sheep Tribe Camp - Forest Chest ID #46",
            "Sheep Tribe Camp - Forest Chest ID #47",
        ]))
        map_mcs.add_locations(get_location_names_with_ids([
            "Mechat Crash Site Chest ID #26",
            "Mechat Crash Site Chest ID #28",
            "Mechat Crash Site Chest ID #29",
            "Mechat Crash Site Chest ID #30",
            "Mechat Crash Site Chest ID #34",
            "Mechat Crash Site Chest ID #35",
        ]))
        map_mt.add_locations(get_location_names_with_ids([
            "Mural Town Chest ID #21",
            "Mural Town Chest ID #65",
            "Mural Town Chest ID #71",
            "Mural Town Chest ID #78",
            "Mural Town Chest ID #80",
            "Mural Town Chest ID #82",
            "Mural Town Chest ID #87",
            "Mural Town Chest ID #95",
            "Mural Town Chest ID #97",
        ]))
        map_tvc.add_locations(get_location_names_with_ids([
            "Talta Village Camp Chest ID #41",
            "Talta Village Camp Chest ID #57",
            "Talta Village Camp Chest ID #58",
            "Talta Village Camp Chest ID #59",
        ]))
        map_jct_bt.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower Chest ID #25",
            "Jibral Castle Town - Bell Tower Chest ID #33",
        ]))
        map_jct.add_locations(get_location_names_with_ids([
            "Jibral Castle Town Chest ID #113",
            "Jibral Castle Town Chest ID #137",
            "Jibral Castle Town Chest ID #142",
            "Jibral Castle Town Chest ID #145",
            "Jibral Castle Town Chest ID #190",
            "Jibral Castle Town Chest ID #191",
            "Jibral Castle Town Chest ID #192",
            "Jibral Castle Town Chest ID #35",
            "Jibral Castle Town Chest ID #40",
            "Jibral Castle Town Chest ID #42",
        ]))
        map_jct_cg.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Castle Gate Chest ID #13",
            "Jibral Castle Town - Castle Gate Chest ID #15",
        ]))
        map_jc_bh.add_locations(get_location_names_with_ids([
            "Jibral Castle - Basement Hallway Chest ID #24",
            "Jibral Castle - Basement Hallway Chest ID #25",
            "Jibral Castle - Basement Hallway Chest ID #28",
            "Jibral Castle - Basement Hallway Chest ID #29",
        ]))
        map_jc_ic.add_locations(get_location_names_with_ids([
            "Jibral Castle - Inner Courtyard Chest ID #10",
            "Jibral Castle - Inner Courtyard Chest ID #5",
        ]))
        map_av.add_locations(get_location_names_with_ids([
            "Alumaru Village Chest ID #106",
            "Alumaru Village Chest ID #107",
            "Alumaru Village Chest ID #109",
            "Alumaru Village Chest ID #110",
            "Alumaru Village Chest ID #149",
            "Alumaru Village Chest ID #31",
            "Alumaru Village Chest ID #71",
            "Alumaru Village Chest ID #73",
        ]))
        map_bt.add_locations(get_location_names_with_ids([
            "Baroy Town Chest ID #35",
            "Baroy Town Chest ID #91",
        ]))
        map_bt_gr.add_locations(get_location_names_with_ids([
            "Baroy Town - Gate Room Chest ID #37",
        ]))
        map_bt_tb.add_locations(get_location_names_with_ids([
            "Baroy Town - Temple Basement Chest ID #12",
            "Baroy Town - Temple Basement Chest ID #13",
        ]))
        map_pt.add_locations(get_location_names_with_ids([
            "Pachess Town Chest ID #101",
            "Pachess Town Chest ID #108",
            "Pachess Town Chest ID #111",
            "Pachess Town Chest ID #112",
            "Pachess Town Chest ID #114",
            "Pachess Town Chest ID #116",
            "Pachess Town Chest ID #136",
            "Pachess Town Chest ID #137",
            "Pachess Town Chest ID #158",
            "Pachess Town Chest ID #160",
            "Pachess Town Chest ID #77",
            "Pachess Town Chest ID #80",
            "Pachess Town Chest ID #82",
            "Pachess Town Chest ID #84",
            "Pachess Town Chest ID #85",
            "Pachess Town Chest ID #86",
            "Pachess Town Chest ID #87",
            "Pachess Town Chest ID #95",
        ]))
        map_dv.add_locations(get_location_names_with_ids([
            "Devour Village Chest ID #101",
            "Devour Village Chest ID #102",
            "Devour Village Chest ID #111",
            "Devour Village Chest ID #40",
        ]))
        map_nv.add_locations(get_location_names_with_ids([
            "Noluta Village Chest ID #106",
            "Noluta Village Chest ID #107",
            "Noluta Village Chest ID #114",
            "Noluta Village Chest ID #115",
            "Noluta Village Chest ID #116",
            "Noluta Village Chest ID #117",
            "Noluta Village Chest ID #118",
            "Noluta Village Chest ID #119",
            "Noluta Village Chest ID #120",
            "Noluta Village Chest ID #121",
            "Noluta Village Chest ID #122",
            "Noluta Village Chest ID #123",
        ]))
        map_kv.add_locations(get_location_names_with_ids([
            "Kelaso Village Chest ID #33",
            "Kelaso Village Chest ID #35",
        ]))
        map_kv_u.add_locations(get_location_names_with_ids([
            "Kelaso Village - Underground Chest ID #116",
            "Kelaso Village - Underground Chest ID #29",
            "Kelaso Village - Underground Chest ID #30",
        ]))
        map_mrc.add_locations(get_location_names_with_ids([
            "Mecha Robo Cube Chest ID #14",
            "Mecha Robo Cube Chest ID #24",
            "Mecha Robo Cube Chest ID #27",
            "Mecha Robo Cube Chest ID #28",
            "Mecha Robo Cube Chest ID #37",
            "Mecha Robo Cube Chest ID #41",
            "Mecha Robo Cube Chest ID #45",
            "Mecha Robo Cube Chest ID #54",
            "Mecha Robo Cube Chest ID #65",
            "Mecha Robo Cube Chest ID #66",
        ]))
        map_stc_lm.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Lal Mountains Chest ID #20",
            "Sheep Tribe Camp - Lal Mountains Chest ID #26",
            "Sheep Tribe Camp - Lal Mountains Chest ID #28",
            "Sheep Tribe Camp - Lal Mountains Chest ID #29",
            "Sheep Tribe Camp - Lal Mountains Chest ID #32",
            "Sheep Tribe Camp - Lal Mountains Chest ID #33",
            "Sheep Tribe Camp - Lal Mountains Chest ID #34",
            "Sheep Tribe Camp - Lal Mountains Chest ID #37",
            "Sheep Tribe Camp - Lal Mountains Chest ID #6",
        ]))
        map_jc_1fgh.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall Chest ID #24",
            "Jibral Castle - 1F Great Hall Chest ID #63",
            "Jibral Castle - 1F Great Hall Chest ID #72",
            "Jibral Castle - 1F Great Hall Chest ID #76",
        ]))
        map_lv_vch_b.add_locations(get_location_names_with_ids([
            "Lago Village - Village Chief's House - Basement Chest ID #11",
        ]))
        map_lv_omh.add_locations(get_location_names_with_ids([
            "Lago Village - Old Man's House Chest ID #5",
        ]))
        map_lv_ph_1f.add_locations(get_location_names_with_ids([
            "Lago Village - Plant-Lover's House - 1F Chest ID #12",
            "Lago Village - Plant-Lover's House - 1F Chest ID #13",
            "Lago Village - Plant-Lover's House - 1F Chest ID #14",
            "Lago Village - Plant-Lover's House - 1F Chest ID #15",
        ]))
        map_lv_th.add_locations(get_location_names_with_ids([
            "Lago Village - Town Hall Chest ID #105",
            "Lago Village - Town Hall Chest ID #107",
            "Lago Village - Town Hall Chest ID #77",
        ]))
        map_lv_mh_1f.add_locations(get_location_names_with_ids([
            "Lago Village - Marumaro's House - 1F Chest ID #13",
            "Lago Village - Marumaro's House - 1F Chest ID #9",
        ]))
        map_tv_ph.add_locations(get_location_names_with_ids([
            "Talta Village - Private House Chest ID #6",
        ]))
        map_tv_sh.add_locations(get_location_names_with_ids([
            "Talta Village - Shu's House Chest ID #10",
            "Talta Village - Shu's House Chest ID #11",
        ]))
        map_tv_jh_1f.add_locations(get_location_names_with_ids([
            "Talta Village - Jiro's House - 1F Chest ID #11",
            "Talta Village - Jiro's House - 1F Chest ID #12",
        ]))
        map_tv_jh_2f.add_locations(get_location_names_with_ids([
            "Talta Village - Jiro's House - 2F Chest ID #11",
        ]))
        map_tv_kh_1f.add_locations(get_location_names_with_ids([
            "Talta Village - Kluke's House - 1F Chest ID #14",
        ]))
        map_tv_is.add_locations(get_location_names_with_ids([
            "Talta Village - Item Shop Chest ID #11",
            "Talta Village - Item Shop Chest ID #12",
            "Talta Village - Item Shop Chest ID #13",
            "Talta Village - Item Shop Chest ID #14",
            "Talta Village - Item Shop Chest ID #3",
        ]))
        map_jct_bt_sr.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #14",
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #15",
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #16",
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #23",
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #24",
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #25",
            "Jibral Castle Town - Bell Tower - Shady Room Chest ID #26",
        ]))
        map_jct_bt_hbtf.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #10",
            "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #3",
            "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #6",
            "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #7",
            "Jibral Castle Town - Bell Tower - House by the Fountain Chest ID #8",
        ]))
        map_jct_bt_bo.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #15",
            "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #4",
            "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #8",
            "Jibral Castle Town - Bell Tower - Bodyguard's Office Chest ID #9",
        ]))
        map_jct_bt_vw.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Vase Workshop Chest ID #5",
        ]))
        map_jct_bt_saas.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Spell and Accessory Shop Chest ID #7",
            "Jibral Castle Town - Bell Tower - Spell and Accessory Shop Chest ID #8",
        ]))
        map_jct_bt_i_1f.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Inn - 1F Chest ID #51",
            "Jibral Castle Town - Bell Tower - Inn - 1F Chest ID #54",
            "Jibral Castle Town - Bell Tower - Inn - 1F Chest ID #55",
        ]))
        map_jct_bt_i_2f.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #14",
            "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #33",
            "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #34",
            "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #35",
            "Jibral Castle Town - Bell Tower - Inn - 2F Chest ID #36",
        ]))
        map_jct_bt_is.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Item Shop Chest ID #6",
        ]))
        map_jct_bt_cj.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #12",
            "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #14",
            "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #20",
            "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #27",
            "Jibral Castle Town - Bell Tower - Cafe Jibral Chest ID #8",
        ]))
        map_jc_1fgh_k.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Kitchen Chest ID #10",
        ]))
        map_jc_1fgh_gq.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #13",
            "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #14",
            "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #15",
            "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #16",
            "Jibral Castle - 1F Great Hall - Guest Quarters Chest ID #17",
        ]))
        map_jc_1fgh_bwq.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters Chest ID #10",
            "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters Chest ID #11",
            "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters Chest ID #12",
        ]))
        map_jc_1fgh_mosh.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Minister of State's Hall Chest ID #4",
        ]))
        map_jc_1fgh_smh.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Senior Minister's Hall Chest ID #26",
            "Jibral Castle - 1F Great Hall - Senior Minister's Hall Chest ID #34",
        ]))
        map_jc_1fgh_zq.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Zola's Quarters Chest ID #19",
            "Jibral Castle - 1F Great Hall - Zola's Quarters Chest ID #23",
            "Jibral Castle - 1F Great Hall - Zola's Quarters Chest ID #24",
        ]))
        map_jc_1fgh_kq.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - King's Quarters Chest ID #8",
        ]))
        map_jc_1fgh_swq.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #11",
            "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #12",
            "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #13",
            "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #14",
            "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters Chest ID #15",
        ]))
        map_jc_1fgh_eel.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Eternal Engine Lab Chest ID #10",
        ]))
        map_jc_1fgh_l.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall - Lounge Chest ID #7",
        ]))
        map_av_sfh.add_locations(get_location_names_with_ids([
            "Alumaru Village - Sura-Sura's Friend's House Chest ID #11",
            "Alumaru Village - Sura-Sura's Friend's House Chest ID #12",
            "Alumaru Village - Sura-Sura's Friend's House Chest ID #13",
            "Alumaru Village - Sura-Sura's Friend's House Chest ID #14",
        ]))
        map_av_sh.add_locations(get_location_names_with_ids([
            "Alumaru Village - Scholar's House Chest ID #12",
        ]))
        map_av_i_2f.add_locations(get_location_names_with_ids([
            "Alumaru Village - Inn - 2F Chest ID #3",
            "Alumaru Village - Inn - 2F Chest ID #4",
            "Alumaru Village - Inn - 2F Chest ID #5",
        ]))
        map_bt_wr_1f.add_locations(get_location_names_with_ids([
            "Baroy Town - Waiting Room - 1F Chest ID #10",
            "Baroy Town - Waiting Room - 1F Chest ID #11",
            "Baroy Town - Waiting Room - 1F Chest ID #12",
        ]))
        map_bt_wr_2f.add_locations(get_location_names_with_ids([
            "Baroy Town - Waiting Room - 2F Chest ID #5",
        ]))
        map_bt_hnt.add_locations(get_location_names_with_ids([
            "Baroy Town - House Near Temple Chest ID #6",
            "Baroy Town - House Near Temple Chest ID #7",
            "Baroy Town - House Near Temple Chest ID #8",
        ]))
        map_bt_hbgs.add_locations(get_location_names_with_ids([
            "Baroy Town - House by General Store Chest ID #6",
            "Baroy Town - House by General Store Chest ID #7",
            "Baroy Town - House by General Store Chest ID #8",
        ]))
        map_bt_rg.add_locations(get_location_names_with_ids([
            "Baroy Town - Rebuilding Garage Chest ID #10",
            "Baroy Town - Rebuilding Garage Chest ID #11",
            "Baroy Town - Rebuilding Garage Chest ID #8",
            "Baroy Town - Rebuilding Garage Chest ID #9",
        ]))
        map_bt_i_2f.add_locations(get_location_names_with_ids([
            "Baroy Town - Inn - 2F Chest ID #3",
            "Baroy Town - Inn - 2F Chest ID #4",
            "Baroy Town - Inn - 2F Chest ID #5",
            "Baroy Town - Inn - 2F Chest ID #6",
        ]))
        map_bt_mr.add_locations(get_location_names_with_ids([
            "Baroy Town - Maintenance Room Chest ID #4",
        ]))
        map_bt_cr.add_locations(get_location_names_with_ids([
            "Baroy Town - Control Room Chest ID #4",
        ]))
        map_pt_ph.add_locations(get_location_names_with_ids([
            "Pachess Town - Pacifist's House Chest ID #6",
        ]))
        map_pt_mbh.add_locations(get_location_names_with_ids([
            "Pachess Town - Mr. Bederay's House Chest ID #8",
        ]))
        map_pt_lfh.add_locations(get_location_names_with_ids([
            "Pachess Town - Large Family's House Chest ID #10",
            "Pachess Town - Large Family's House Chest ID #9",
        ]))
        map_pt_i.add_locations(get_location_names_with_ids([
            "Pachess Town - Inn Chest ID #27",
            "Pachess Town - Inn Chest ID #28",
            "Pachess Town - Inn Chest ID #29",
            "Pachess Town - Inn Chest ID #30",
            "Pachess Town - Inn Chest ID #31",
        ]))
        map_pt_eh.add_locations(get_location_names_with_ids([
            "Pachess Town - Elder's House Chest ID #24",
            "Pachess Town - Elder's House Chest ID #25",
            "Pachess Town - Elder's House Chest ID #26",
            "Pachess Town - Elder's House Chest ID #27",
        ]))
        map_dv_olh_1f.add_locations(get_location_names_with_ids([
            "Devour Village - Old Lady's House - 1F Chest ID #10",
            "Devour Village - Old Lady's House - 1F Chest ID #11",
        ]))
        map_dv_olh_2f.add_locations(get_location_names_with_ids([
            "Devour Village - Old Lady's House - 2F Chest ID #8",
            "Devour Village - Old Lady's House - 2F Chest ID #9",
        ]))
        map_dv_i.add_locations(get_location_names_with_ids([
            "Devour Village - Inn Chest ID #15",
            "Devour Village - Inn Chest ID #16",
        ]))
        map_dv_ph.add_locations(get_location_names_with_ids([
            "Devour Village - Private House Chest ID #5",
            "Devour Village - Private House Chest ID #6",
            "Devour Village - Private House Chest ID #7",
            "Devour Village - Private House Chest ID #8",
        ]))
        map_dv_ph_vo.add_locations(get_location_names_with_ids([
            "Devour Village - Private House - Village Outskirts Chest ID #10",
            "Devour Village - Private House - Village Outskirts Chest ID #7",
            "Devour Village - Private House - Village Outskirts Chest ID #8",
            "Devour Village - Private House - Village Outskirts Chest ID #9",
        ]))
        map_nv_omh.add_locations(get_location_names_with_ids([
            "Noluta Village - Old Man's House Chest ID #10",
            "Noluta Village - Old Man's House Chest ID #6",
            "Noluta Village - Old Man's House Chest ID #7",
            "Noluta Village - Old Man's House Chest ID #8",
        ]))
        map_nv_fh.add_locations(get_location_names_with_ids([
            "Noluta Village - Frado's House Chest ID #6",
        ]))
        map_nv_i.add_locations(get_location_names_with_ids([
            "Noluta Village - Inn Chest ID #10",
        ]))
        map_kv_fh.add_locations(get_location_names_with_ids([
            "Kelaso Village - Feenu's House Chest ID #16",
            "Kelaso Village - Feenu's House Chest ID #17",
        ]))
        map_kv_i.add_locations(get_location_names_with_ids([
            "Kelaso Village - Inn Chest ID #12",
            "Kelaso Village - Inn Chest ID #13",
            "Kelaso Village - Inn Chest ID #14",
            "Kelaso Village - Inn Chest ID #15",
            "Kelaso Village - Inn Chest ID #16",
        ]))
        map_kv_kl.add_locations(get_location_names_with_ids([
            "Kelaso Village - Kelaso Lodge Chest ID #11",
        ]))
        map_nv_is.add_locations(get_location_names_with_ids([
            "Noluta Village - Item Shop Chest ID #8",
            "Noluta Village - Item Shop Chest ID #9",
        ]))
        map_nv_saas.add_locations(get_location_names_with_ids([
            "Noluta Village - Spell and Accessory Shop Chest ID #12",
            "Noluta Village - Spell and Accessory Shop Chest ID #13",
        ]))
        map_pt_bfh.add_locations(get_location_names_with_ids([
            "Pachess Town - Big Family's House Chest ID #10",
            "Pachess Town - Big Family's House Chest ID #9",
        ]))
        map_tv_i.add_locations(get_location_names_with_ids([
            "Talta Village - Inn Chest ID #11",
            "Talta Village - Inn Chest ID #12",
            "Talta Village - Inn Chest ID #13",
            "Talta Village - Inn Chest ID #3",
            "Talta Village - Inn Chest ID #9",
        ]))
        map_jct_i_2f.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Inn - 2F Chest ID #14",
            "Jibral Castle Town - Inn - 2F Chest ID #33",
            "Jibral Castle Town - Inn - 2F Chest ID #34",
            "Jibral Castle Town - Inn - 2F Chest ID #35",
            "Jibral Castle Town - Inn - 2F Chest ID #36",
        ]))
        map_ar_c.add_locations(get_location_names_with_ids([
            "Ancient Ruins - Caverns Chest ID #22",
            "Ancient Ruins - Caverns Chest ID #23",
            "Ancient Ruins - Caverns Chest ID #25",
            "Ancient Ruins - Caverns Chest ID #26",
            "Ancient Ruins - Caverns Chest ID #27",
            "Ancient Ruins - Caverns Chest ID #28",
            "Ancient Ruins - Caverns Chest ID #30",
            "Ancient Ruins - Caverns Chest ID #35",
            "Ancient Ruins - Caverns Chest ID #37",
            "Ancient Ruins - Caverns Chest ID #47",
            "Ancient Ruins - Caverns Chest ID #48",
            "Ancient Ruins - Caverns Chest ID #49",
            "Ancient Ruins - Caverns Chest ID #54",
        ]))
        map_ff.add_locations(get_location_names_with_ids([
            "Flying Fortress Chest ID #17",
            "Flying Fortress Chest ID #55",
            "Flying Fortress Chest ID #56",
            "Flying Fortress Chest ID #57",
            "Flying Fortress Chest ID #8",
        ]))
        map_lw_e.add_locations(get_location_names_with_ids([
            "Lot Wilderness - East Chest ID #100",
            "Lot Wilderness - East Chest ID #101",
            "Lot Wilderness - East Chest ID #104",
            "Lot Wilderness - East Chest ID #106",
            "Lot Wilderness - East Chest ID #108",
            "Lot Wilderness - East Chest ID #26",
            "Lot Wilderness - East Chest ID #30",
            "Lot Wilderness - East Chest ID #47",
            "Lot Wilderness - East Chest ID #51",
            "Lot Wilderness - East Chest ID #55",
            "Lot Wilderness - East Chest ID #68",
            "Lot Wilderness - East Chest ID #75",
            "Lot Wilderness - East Chest ID #78",
            "Lot Wilderness - East Chest ID #92",
            "Lot Wilderness - East Chest ID #98",
        ]))
        map_lw_w.add_locations(get_location_names_with_ids([
            "Lot Wilderness - West Chest ID #16",
            "Lot Wilderness - West Chest ID #17",
            "Lot Wilderness - West Chest ID #18",
            "Lot Wilderness - West Chest ID #19",
            "Lot Wilderness - West Chest ID #20",
            "Lot Wilderness - West Chest ID #54",
            "Lot Wilderness - West Chest ID #79",
            "Lot Wilderness - West Chest ID #87",
            "Lot Wilderness - West Chest ID #91",
            "Lot Wilderness - West Chest ID #95",
        ]))
        map_dm_1f.add_locations(get_location_names_with_ids([
            "Drill Machine - 1F Chest ID #22",
            "Drill Machine - 1F Chest ID #23",
            "Drill Machine - 1F Chest ID #24",
            "Drill Machine - 1F Chest ID #26",
            "Drill Machine - 1F Chest ID #27",
        ]))
        map_dm_2f.add_locations(get_location_names_with_ids([
            "Drill Machine - 2F Chest ID #11",
            "Drill Machine - 2F Chest ID #12",
            "Drill Machine - 2F Chest ID #24",
            "Drill Machine - 2F Chest ID #25",
            "Drill Machine - 2F Chest ID #26",
            "Drill Machine - 2F Chest ID #29",
        ]))
        map_ahr_1f.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - 1F Chest ID #17",
            "Ancient Hospital Ruins - 1F Chest ID #19",
            "Ancient Hospital Ruins - 1F Chest ID #23",
            "Ancient Hospital Ruins - 1F Chest ID #24",
            "Ancient Hospital Ruins - 1F Chest ID #26",
            "Ancient Hospital Ruins - 1F Chest ID #38",
            "Ancient Hospital Ruins - 1F Chest ID #41",
            "Ancient Hospital Ruins - 1F Chest ID #47",
            "Ancient Hospital Ruins - 1F Chest ID #49",
        ]))
        map_ahr_2f.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - 2F Chest ID #44",
            "Ancient Hospital Ruins - 2F Chest ID #50",
            "Ancient Hospital Ruins - 2F Chest ID #56",
            "Ancient Hospital Ruins - 2F Chest ID #58",
            "Ancient Hospital Ruins - 2F Chest ID #59",
            "Ancient Hospital Ruins - 2F Chest ID #84",
            "Ancient Hospital Ruins - 2F Chest ID #86",
            "Ancient Hospital Ruins - 2F Chest ID #87",
            "Ancient Hospital Ruins - 2F Chest ID #88",
            "Ancient Hospital Ruins - 2F Chest ID #92",
            "Ancient Hospital Ruins - 2F Chest ID #93",
        ]))
        map_hdr.add_locations(get_location_names_with_ids([
            "Head Doctor's Room Chest ID #13",
            "Head Doctor's Room Chest ID #20",
            "Head Doctor's Room Chest ID #26",
            "Head Doctor's Room Chest ID #4",
        ]))
        map_ahr_3f.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - 3F Chest ID #26",
            "Ancient Hospital Ruins - 3F Chest ID #35",
            "Ancient Hospital Ruins - 3F Chest ID #36",
            "Ancient Hospital Ruins - 3F Chest ID #37",
            "Ancient Hospital Ruins - 3F Chest ID #51",
            "Ancient Hospital Ruins - 3F Chest ID #52",
            "Ancient Hospital Ruins - 3F Chest ID #66",
            "Ancient Hospital Ruins - 3F Chest ID #67",
            "Ancient Hospital Ruins - 3F Chest ID #68",
            "Ancient Hospital Ruins - 3F Chest ID #69",
            "Ancient Hospital Ruins - 3F Chest ID #71",
        ]))
        map_ahr_h.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - Hall Chest ID #18",
            "Ancient Hospital Ruins - Hall Chest ID #19",
            "Ancient Hospital Ruins - Hall Chest ID #20",
        ]))
        map_ahr_ur.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - Urn Room Chest ID #15",
            "Ancient Hospital Ruins - Urn Room Chest ID #27",
            "Ancient Hospital Ruins - Urn Room Chest ID #30",
        ]))
        map_ahr_e.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - Entrance Chest ID #10",
            "Ancient Hospital Ruins - Entrance Chest ID #11",
        ]))
        map_uc.add_locations(get_location_names_with_ids([
            "Undersea Caverns Chest ID #111",
            "Undersea Caverns Chest ID #120",
            "Undersea Caverns Chest ID #122",
            "Undersea Caverns Chest ID #128",
            "Undersea Caverns Chest ID #132",
            "Undersea Caverns Chest ID #159",
            "Undersea Caverns Chest ID #27",
            "Undersea Caverns Chest ID #29",
            "Undersea Caverns Chest ID #30",
            "Undersea Caverns Chest ID #31",
            "Undersea Caverns Chest ID #32",
            "Undersea Caverns Chest ID #33",
        ]))
        map_fotd.add_locations(get_location_names_with_ids([
            "Forest of the Dead Chest ID #10",
            "Forest of the Dead Chest ID #100",
            "Forest of the Dead Chest ID #101",
            "Forest of the Dead Chest ID #102",
            "Forest of the Dead Chest ID #103",
            "Forest of the Dead Chest ID #104",
            "Forest of the Dead Chest ID #105",
            "Forest of the Dead Chest ID #106",
            "Forest of the Dead Chest ID #107",
            "Forest of the Dead Chest ID #108",
            "Forest of the Dead Chest ID #109",
            "Forest of the Dead Chest ID #11",
            "Forest of the Dead Chest ID #110",
            "Forest of the Dead Chest ID #111",
            "Forest of the Dead Chest ID #112",
            "Forest of the Dead Chest ID #113",
            "Forest of the Dead Chest ID #114",
            "Forest of the Dead Chest ID #115",
            "Forest of the Dead Chest ID #116",
            "Forest of the Dead Chest ID #117",
            "Forest of the Dead Chest ID #118",
            "Forest of the Dead Chest ID #119",
            "Forest of the Dead Chest ID #130",
            "Forest of the Dead Chest ID #145",
            "Forest of the Dead Chest ID #154",
            "Forest of the Dead Chest ID #158",
            "Forest of the Dead Chest ID #167",
            "Forest of the Dead Chest ID #168",
            "Forest of the Dead Chest ID #178",
            "Forest of the Dead Chest ID #9",
            "Forest of the Dead Chest ID #99",
        ]))
        map_gm.add_locations(get_location_names_with_ids([
            "Gul Mountains Chest ID #10",
            "Gul Mountains Chest ID #100",
            "Gul Mountains Chest ID #101",
            "Gul Mountains Chest ID #102",
            "Gul Mountains Chest ID #105",
            "Gul Mountains Chest ID #106",
            "Gul Mountains Chest ID #109",
            "Gul Mountains Chest ID #11",
            "Gul Mountains Chest ID #12",
            "Gul Mountains Chest ID #73",
            "Gul Mountains Chest ID #74",
            "Gul Mountains Chest ID #77",
            "Gul Mountains Chest ID #8",
            "Gul Mountains Chest ID #84",
            "Gul Mountains Chest ID #85",
            "Gul Mountains Chest ID #86",
            "Gul Mountains Chest ID #87",
            "Gul Mountains Chest ID #88",
            "Gul Mountains Chest ID #9",
            "Gul Mountains Chest ID #94",
            "Gul Mountains Chest ID #95",
            "Gul Mountains Chest ID #96",
            "Gul Mountains Chest ID #97",
            "Gul Mountains Chest ID #98",
            "Gul Mountains Chest ID #99",
        ]))
        map_mv_w.add_locations(get_location_names_with_ids([
            "Mural Valley - West Chest ID #103",
            "Mural Valley - West Chest ID #104",
            "Mural Valley - West Chest ID #105",
            "Mural Valley - West Chest ID #106",
            "Mural Valley - West Chest ID #107",
            "Mural Valley - West Chest ID #108",
            "Mural Valley - West Chest ID #111",
            "Mural Valley - West Chest ID #113",
            "Mural Valley - West Chest ID #115",
            "Mural Valley - West Chest ID #27",
            "Mural Valley - West Chest ID #29",
            "Mural Valley - West Chest ID #30",
            "Mural Valley - West Chest ID #31",
            "Mural Valley - West Chest ID #32",
            "Mural Valley - West Chest ID #51",
            "Mural Valley - West Chest ID #69",
            "Mural Valley - West Chest ID #70",
            "Mural Valley - West Chest ID #71",
            "Mural Valley - West Chest ID #77",
            "Mural Valley - West Chest ID #83",
            "Mural Valley - West Chest ID #84",
            "Mural Valley - West Chest ID #85",
            "Mural Valley - West Chest ID #95",
            "Mural Valley - West Chest ID #96",
            "Mural Valley - West Chest ID #99",
        ]))
        map_mv_e.add_locations(get_location_names_with_ids([
            "Mural Valley - East Chest ID #102",
            "Mural Valley - East Chest ID #105",
            "Mural Valley - East Chest ID #106",
            "Mural Valley - East Chest ID #107",
            "Mural Valley - East Chest ID #109",
            "Mural Valley - East Chest ID #111",
            "Mural Valley - East Chest ID #112",
            "Mural Valley - East Chest ID #121",
            "Mural Valley - East Chest ID #122",
            "Mural Valley - East Chest ID #125",
            "Mural Valley - East Chest ID #127",
            "Mural Valley - East Chest ID #128",
            "Mural Valley - East Chest ID #129",
            "Mural Valley - East Chest ID #130",
            "Mural Valley - East Chest ID #134",
            "Mural Valley - East Chest ID #135",
            "Mural Valley - East Chest ID #69",
            "Mural Valley - East Chest ID #70",
            "Mural Valley - East Chest ID #76",
            "Mural Valley - East Chest ID #77",
            "Mural Valley - East Chest ID #81",
            "Mural Valley - East Chest ID #82",
            "Mural Valley - East Chest ID #83",
        ]))
        map_rtj.add_locations(get_location_names_with_ids([
            "Road to Jibral Chest ID #102",
            "Road to Jibral Chest ID #24",
        ]))
        map_ff_1f.add_locations(get_location_names_with_ids([
            "Flying Fortress - 1F Chest ID #13",
            "Flying Fortress - 1F Chest ID #15",
            "Flying Fortress - 1F Chest ID #20",
            "Flying Fortress - 1F Chest ID #27",
        ]))
        map_ff_2f.add_locations(get_location_names_with_ids([
            "Flying Fortress - 2F Chest ID #107",
            "Flying Fortress - 2F Chest ID #108",
            "Flying Fortress - 2F Chest ID #109",
            "Flying Fortress - 2F Chest ID #42",
            "Flying Fortress - 2F Chest ID #45",
            "Flying Fortress - 2F Chest ID #47",
            "Flying Fortress - 2F Chest ID #48",
            "Flying Fortress - 2F Chest ID #49",
            "Flying Fortress - 2F Chest ID #51",
            "Flying Fortress - 2F Chest ID #52",
            "Flying Fortress - 2F Chest ID #53",
            "Flying Fortress - 2F Chest ID #91",
            "Flying Fortress - 2F Chest ID #92",
            "Flying Fortress - 2F Chest ID #94",
            "Flying Fortress - 2F Chest ID #95",
            "Flying Fortress - 2F Chest ID #96",
        ]))
        map_lf.add_locations(get_location_names_with_ids([
            "Laser Field Chest ID #147",
            "Laser Field Chest ID #161",
            "Laser Field Chest ID #163",
            "Laser Field Chest ID #164",
            "Laser Field Chest ID #165",
            "Laser Field Chest ID #55",
            "Laser Field Chest ID #56",
            "Laser Field Chest ID #57",
            "Laser Field Chest ID #58",
            "Laser Field Chest ID #64",
            "Laser Field Chest ID #78",
            "Laser Field Chest ID #79",
            "Laser Field Chest ID #80",
            "Laser Field Chest ID #81",
            "Laser Field Chest ID #83",
            "Laser Field Chest ID #84",
            "Laser Field Chest ID #85",
            "Laser Field Chest ID #86",
            "Laser Field Chest ID #87",
            "Laser Field Chest ID #88",
            "Laser Field Chest ID #89",
        ]))
        map_ur.add_locations(get_location_names_with_ids([
            "Underground River Chest ID #100",
            "Underground River Chest ID #101",
            "Underground River Chest ID #213",
            "Underground River Chest ID #224",
            "Underground River Chest ID #231",
            "Underground River Chest ID #251",
            "Underground River Chest ID #72",
            "Underground River Chest ID #73",
            "Underground River Chest ID #76",
            "Underground River Chest ID #96",
        ]))
        map_af.add_locations(get_location_names_with_ids([
            "Ancient Factory Chest ID #102",
            "Ancient Factory Chest ID #103",
            "Ancient Factory Chest ID #104",
            "Ancient Factory Chest ID #107",
            "Ancient Factory Chest ID #108",
            "Ancient Factory Chest ID #116",
            "Ancient Factory Chest ID #181",
            "Ancient Factory Chest ID #185",
            "Ancient Factory Chest ID #186",
            "Ancient Factory Chest ID #187",
            "Ancient Factory Chest ID #195",
            "Ancient Factory Chest ID #196",
            "Ancient Factory Chest ID #209",
            "Ancient Factory Chest ID #217",
            "Ancient Factory Chest ID #231",
            "Ancient Factory Chest ID #239",
            "Ancient Factory Chest ID #92",
            "Ancient Factory Chest ID #94",
            "Ancient Factory Chest ID #95",
        ]))
        map_wh.add_locations(get_location_names_with_ids([
            "Wire Highlands Chest ID #11",
            "Wire Highlands Chest ID #12",
            "Wire Highlands Chest ID #32",
            "Wire Highlands Chest ID #33",
            "Wire Highlands Chest ID #34",
        ]))
        map_ap_m.add_locations(get_location_names_with_ids([
            "Ancient Prison - Moat Chest ID #106",
            "Ancient Prison - Moat Chest ID #108",
            "Ancient Prison - Moat Chest ID #110",
            "Ancient Prison - Moat Chest ID #111",
            "Ancient Prison - Moat Chest ID #189",
        ]))
        map_pt_u.add_locations(get_location_names_with_ids([
            "Pachess Town - Underground Chest ID #175",
            "Pachess Town - Underground Chest ID #29",
            "Pachess Town - Underground Chest ID #34",
            "Pachess Town - Underground Chest ID #7",
            "Pachess Town - Underground Chest ID #8",
        ]))
        map_nf_1fh.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 1F Hallway Chest ID #18",
            "Nene's Fortress - 1F Hallway Chest ID #27",
            "Nene's Fortress - 1F Hallway Chest ID #28",
        ]))
        map_nf_2fh.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 2F Hallway Chest ID #13",
            "Nene's Fortress - 2F Hallway Chest ID #31",
            "Nene's Fortress - 2F Hallway Chest ID #43",
        ]))
        map_nf_3fh.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 3F Hallway Chest ID #20",
            "Nene's Fortress - 3F Hallway Chest ID #33",
        ]))
        map_nf_4fh.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 4F Hallway Chest ID #20",
            "Nene's Fortress - 4F Hallway Chest ID #40",
        ]))
        map_nf_5fh.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 5F Hallway Chest ID #38",
            "Nene's Fortress - 5F Hallway Chest ID #39",
            "Nene's Fortress - 5F Hallway Chest ID #40",
            "Nene's Fortress - 5F Hallway Chest ID #41",
        ]))
        map_df.add_locations(get_location_names_with_ids([
            "Devour Forest Chest ID #116",
            "Devour Forest Chest ID #117",
            "Devour Forest Chest ID #118",
            "Devour Forest Chest ID #119",
            "Devour Forest Chest ID #120",
            "Devour Forest Chest ID #121",
            "Devour Forest Chest ID #122",
            "Devour Forest Chest ID #129",
            "Devour Forest Chest ID #157",
            "Devour Forest Chest ID #183",
            "Devour Forest Chest ID #184",
            "Devour Forest Chest ID #191",
            "Devour Forest Chest ID #202",
            "Devour Forest Chest ID #203",
            "Devour Forest Chest ID #204",
            "Devour Forest Chest ID #205",
            "Devour Forest Chest ID #22",
            "Devour Forest Chest ID #26",
            "Devour Forest Chest ID #40",
        ]))
        map_ar_f.add_locations(get_location_names_with_ids([
            "Ancient Ruins - Forest Chest ID #128",
            "Ancient Ruins - Forest Chest ID #132",
            "Ancient Ruins - Forest Chest ID #14",
            "Ancient Ruins - Forest Chest ID #152",
            "Ancient Ruins - Forest Chest ID #54",
            "Ancient Ruins - Forest Chest ID #55",
            "Ancient Ruins - Forest Chest ID #56",
            "Ancient Ruins - Forest Chest ID #57",
            "Ancient Ruins - Forest Chest ID #58",
            "Ancient Ruins - Forest Chest ID #59",
            "Ancient Ruins - Forest Chest ID #60",
            "Ancient Ruins - Forest Chest ID #61",
            "Ancient Ruins - Forest Chest ID #62",
            "Ancient Ruins - Forest Chest ID #63",
            "Ancient Ruins - Forest Chest ID #64",
            "Ancient Ruins - Forest Chest ID #65",
        ]))
        map_sc_l1.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 1 Chest ID #81",
            "Sea Cube - Level 1 Chest ID #82",
            "Sea Cube - Level 1 Chest ID #83",
        ]))
        map_sc_l2.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 2 Chest ID #51",
            "Sea Cube - Level 2 Chest ID #53",
            "Sea Cube - Level 2 Chest ID #54",
            "Sea Cube - Level 2 Chest ID #55",
            "Sea Cube - Level 2 Chest ID #56",
        ]))
        map_sc_l3.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 3 Chest ID #10",
            "Sea Cube - Level 3 Chest ID #30",
            "Sea Cube - Level 3 Chest ID #31",
            "Sea Cube - Level 3 Chest ID #37",
            "Sea Cube - Level 3 Chest ID #48",
            "Sea Cube - Level 3 Chest ID #49",
            "Sea Cube - Level 3 Chest ID #9",
        ]))
        map_sc_da.add_locations(get_location_names_with_ids([
            "Sea Cube - Deepest Area Chest ID #61",
            "Sea Cube - Deepest Area Chest ID #62",
            "Sea Cube - Deepest Area Chest ID #63",
            "Sea Cube - Deepest Area Chest ID #64",
            "Sea Cube - Deepest Area Chest ID #66",
            "Sea Cube - Deepest Area Chest ID #67",
            "Sea Cube - Deepest Area Chest ID #68",
            "Sea Cube - Deepest Area Chest ID #86",
            "Sea Cube - Deepest Area Chest ID #87",
        ]))
        map_sc_h.add_locations(get_location_names_with_ids([
            "Sea Cube - Hall Chest ID #9",
        ]))
        map_mb_1f.add_locations(get_location_names_with_ids([
            "Mecha Base - 1F Chest ID #105",
            "Mecha Base - 1F Chest ID #106",
            "Mecha Base - 1F Chest ID #107",
            "Mecha Base - 1F Chest ID #108",
            "Mecha Base - 1F Chest ID #72",
            "Mecha Base - 1F Chest ID #73",
        ]))
        map_mb_2f.add_locations(get_location_names_with_ids([
            "Mecha Base - 2F Chest ID #21",
            "Mecha Base - 2F Chest ID #22",
            "Mecha Base - 2F Chest ID #24",
            "Mecha Base - 2F Chest ID #42",
        ]))
        map_mb_3f.add_locations(get_location_names_with_ids([
            "Mecha Base - 3F Chest ID #69",
            "Mecha Base - 3F Chest ID #70",
            "Mecha Base - 3F Chest ID #86",
            "Mecha Base - 3F Chest ID #87",
            "Mecha Base - 3F Chest ID #88",
            "Mecha Base - 3F Chest ID #89",
            "Mecha Base - 3F Chest ID #91",
            "Mecha Base - 3F Chest ID #92",
            "Mecha Base - 3F Chest ID #93",
        ]))
        map_mb_4f.add_locations(get_location_names_with_ids([
            "Mecha Base - 4F Chest ID #29",
            "Mecha Base - 4F Chest ID #30",
            "Mecha Base - 4F Chest ID #43",
            "Mecha Base - 4F Chest ID #44",
            "Mecha Base - 4F Chest ID #45",
            "Mecha Base - 4F Chest ID #46",
        ]))
        map_mb_tf.add_locations(get_location_names_with_ids([
            "Mecha Base - Top Floor Chest ID #13",
        ]))
        map_umb_1f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 1F Chest ID #72",
            "Upper Mecha Base - 1F Chest ID #73",
        ]))
        map_umb_2f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 2F Chest ID #21",
            "Upper Mecha Base - 2F Chest ID #22",
            "Upper Mecha Base - 2F Chest ID #23",
        ]))
        map_umb_3f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 3F Chest ID #69",
            "Upper Mecha Base - 3F Chest ID #70",
            "Upper Mecha Base - 3F Chest ID #71",
        ]))
        map_umb_4f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 4F Chest ID #29",
            "Upper Mecha Base - 4F Chest ID #30",
        ]))
        map_umb_tf.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - Top Floor Chest ID #13",
        ]))
        map_pc.add_locations(get_location_names_with_ids([
            "Primitive Cube Chest ID #14",
        ]))
        map_pc_l1.add_locations(get_location_names_with_ids([
            "Primitive Cube - Level 1 Chest ID #216",
            "Primitive Cube - Level 1 Chest ID #310",
            "Primitive Cube - Level 1 Chest ID #328",
            "Primitive Cube - Level 1 Chest ID #329",
            "Primitive Cube - Level 1 Chest ID #331",
            "Primitive Cube - Level 1 Chest ID #333",
            "Primitive Cube - Level 1 Chest ID #339",
            "Primitive Cube - Level 1 Chest ID #340",
            "Primitive Cube - Level 1 Chest ID #341",
            "Primitive Cube - Level 1 Chest ID #66",
            "Primitive Cube - Level 1 Chest ID #67",
            "Primitive Cube - Level 1 Chest ID #68",
            "Primitive Cube - Level 1 Chest ID #69",
            "Primitive Cube - Level 1 Chest ID #70",
            "Primitive Cube - Level 1 Chest ID #71",
            "Primitive Cube - Level 1 Chest ID #72",
            "Primitive Cube - Level 1 Chest ID #73",
            "Primitive Cube - Level 1 Chest ID #74",
            "Primitive Cube - Level 1 Chest ID #75",
            "Primitive Cube - Level 1 Chest ID #76",
            "Primitive Cube - Level 1 Chest ID #77",
            "Primitive Cube - Level 1 Chest ID #78",
            "Primitive Cube - Level 1 Chest ID #79",
            "Primitive Cube - Level 1 Chest ID #80",
            "Primitive Cube - Level 1 Chest ID #81",
            "Primitive Cube - Level 1 Chest ID #82",
            "Primitive Cube - Level 1 Chest ID #83",
            "Primitive Cube - Level 1 Chest ID #84",
            "Primitive Cube - Level 1 Chest ID #85",
            "Primitive Cube - Level 1 Chest ID #86",
        ]))
        map_pc_l2.add_locations(get_location_names_with_ids([
            "Primitive Cube - Level 2 Chest ID #125",
            "Primitive Cube - Level 2 Chest ID #40",
            "Primitive Cube - Level 2 Chest ID #41",
            "Primitive Cube - Level 2 Chest ID #42",
            "Primitive Cube - Level 2 Chest ID #43",
            "Primitive Cube - Level 2 Chest ID #44",
            "Primitive Cube - Level 2 Chest ID #45",
            "Primitive Cube - Level 2 Chest ID #46",
            "Primitive Cube - Level 2 Chest ID #47",
        ]))
        map_pc_cc.add_locations(get_location_names_with_ids([
            "Primitive Cube - Cauldron Chamber Chest ID #6",
            "Primitive Cube - Cauldron Chamber Chest ID #7",
            "Primitive Cube - Cauldron Chamber Chest ID #8",
            "Primitive Cube - Cauldron Chamber Chest ID #9",
        ]))
        map_ar.add_locations(get_location_names_with_ids([
            "Aurora Ruins Chest ID #18",
            "Aurora Ruins Chest ID #24",
        ]))
        map_ef_c.add_locations(get_location_names_with_ids([
            "Exile Forest - Caverns Chest ID #11",
            "Exile Forest - Caverns Chest ID #7",
            "Exile Forest - Caverns Chest ID #8",
        ]))
        map_ts_1b.add_locations(get_location_names_with_ids([
            "Treasure Storehouse - 1B Chest ID #30",
            "Treasure Storehouse - 1B Chest ID #31",
            "Treasure Storehouse - 1B Chest ID #32",
            "Treasure Storehouse - 1B Chest ID #33",
            "Treasure Storehouse - 1B Chest ID #34",
            "Treasure Storehouse - 1B Chest ID #44",
            "Treasure Storehouse - 1B Chest ID #45",
            "Treasure Storehouse - 1B Chest ID #46",
            "Treasure Storehouse - 1B Chest ID #47",
            "Treasure Storehouse - 1B Chest ID #48",
            "Treasure Storehouse - 1B Chest ID #49",
            "Treasure Storehouse - 1B Chest ID #50",
            "Treasure Storehouse - 1B Chest ID #51",
            "Treasure Storehouse - 1B Chest ID #52",
            "Treasure Storehouse - 1B Chest ID #53",
            "Treasure Storehouse - 1B Chest ID #54",
            "Treasure Storehouse - 1B Chest ID #55",
        ]))
        map_ts_2b.add_locations(get_location_names_with_ids([
            "Treasure Storehouse - 2B Chest ID #19",
            "Treasure Storehouse - 2B Chest ID #20",
            "Treasure Storehouse - 2B Chest ID #21",
            "Treasure Storehouse - 2B Chest ID #22",
            "Treasure Storehouse - 2B Chest ID #63",
        ]))
        map_ts.add_locations(get_location_names_with_ids([
            "Treasure Storehouse Chest ID #10",
            "Treasure Storehouse Chest ID #11",
            "Treasure Storehouse Chest ID #12",
            "Treasure Storehouse Chest ID #13",
            "Treasure Storehouse Chest ID #14",
            "Treasure Storehouse Chest ID #15",
            "Treasure Storehouse Chest ID #16",
            "Treasure Storehouse Chest ID #17",
            "Treasure Storehouse Chest ID #9",
        ]))
        map_wm.add_locations(get_location_names_with_ids([
            "World Map Chest ID #225",
            "World Map Chest ID #226",
            "World Map Chest ID #227",
            "World Map Chest ID #228",
            "World Map Chest ID #230",
            "World Map Chest ID #232",
            "World Map Chest ID #233",
            "World Map Chest ID #234",
            "World Map Chest ID #235",
            "World Map Chest ID #237",
            "World Map Chest ID #238",
            "World Map Chest ID #239",
            "World Map Chest ID #240",
            "World Map Chest ID #241",
            "World Map Chest ID #245",
            "World Map Chest ID #246",
            "World Map Chest ID #247",
            "World Map Chest ID #248",
            "World Map Chest ID #250",
            "World Map Chest ID #253",
            "World Map Chest ID #254",
            "World Map Chest ID #256",
            "World Map Chest ID #258",
            "World Map Chest ID #261",
            "World Map Chest ID #262",
            "World Map Chest ID #263",
            "World Map Chest ID #265",
            "World Map Chest ID #266",
            "World Map Chest ID #267",
            "World Map Chest ID #269",
            "World Map Chest ID #271",
            "World Map Chest ID #272",
            "World Map Chest ID #274",
            "World Map Chest ID #275",
            "World Map Chest ID #278",
            "World Map Chest ID #279",
            "World Map Chest ID #280",
            "World Map Chest ID #281",
            "World Map Chest ID #282",
            "World Map Chest ID #283",
            "World Map Chest ID #284",
            "World Map Chest ID #285",
            "World Map Chest ID #286",
            "World Map Chest ID #287",
            "World Map Chest ID #288",
            "World Map Chest ID #289",
            "World Map Chest ID #290",
            "World Map Chest ID #291",
            "World Map Chest ID #292",
            "World Map Chest ID #293",
            "World Map Chest ID #294",
            "World Map Chest ID #295",
            "World Map Chest ID #296",
            "World Map Chest ID #297",
            "World Map Chest ID #298",
            "World Map Chest ID #299",
            "World Map Chest ID #300",
            "World Map Chest ID #301",
            "World Map Chest ID #305",
            "World Map Chest ID #306",
            "World Map Chest ID #307",
            "World Map Chest ID #308",
            "World Map Chest ID #309",
            "World Map Chest ID #311",
            "World Map Chest ID #313",
            "World Map Chest ID #317",
            "World Map Chest ID #318",
            "World Map Chest ID #319",
            "World Map Chest ID #321",
            "World Map Chest ID #322",
            "World Map Chest ID #323",
            "World Map Chest ID #331",
            "World Map Chest ID #332",
            "World Map Chest ID #334",
            "World Map Chest ID #335",
            "World Map Chest ID #337",
            "World Map Chest ID #338",
            "World Map Chest ID #340",
            "World Map Chest ID #341",
            "World Map Chest ID #342",
            "World Map Chest ID #343",
            "World Map Chest ID #344",
            "World Map Chest ID #345",
            "World Map Chest ID #346",
            "World Map Chest ID #347",
            "World Map Chest ID #348",
            "World Map Chest ID #349",
            "World Map Chest ID #350",
            "World Map Chest ID #351",
            "World Map Chest ID #352",
            "World Map Chest ID #353",
            "World Map Chest ID #356",
            "World Map Chest ID #358",
            "World Map Chest ID #359",
            "World Map Chest ID #361",
            "World Map Chest ID #390",
            "World Map Chest ID #391",
            "World Map Chest ID #392",
            "World Map Chest ID #393",
            "World Map Chest ID #394",
            "World Map Chest ID #395",
            "World Map Chest ID #396",
            "World Map Chest ID #397",
            "World Map Chest ID #398",
            "World Map Chest ID #399",
            "World Map Chest ID #400",
            "World Map Chest ID #401",
            "World Map Chest ID #402",
            "World Map Chest ID #403",
            "World Map Chest ID #404",
            "World Map Chest ID #405",
            "World Map Chest ID #406",
            "World Map Chest ID #407",
            "World Map Chest ID #408",
            "World Map Chest ID #409",
            "World Map Chest ID #410",
            "World Map Chest ID #411",
            "World Map Chest ID #412",
            "World Map Chest ID #413",
            "World Map Chest ID #414",
            "World Map Chest ID #415",
            "World Map Chest ID #416",
            "World Map Chest ID #417",
            "World Map Chest ID #418",
            "World Map Chest ID #419",
            "World Map Chest ID #420",
            "World Map Chest ID #421",
            "World Map Chest ID #422",
            "World Map Chest ID #423",
            "World Map Chest ID #424",
            "World Map Chest ID #425",
            "World Map Chest ID #426",
        ]))

    if world.options.warpsanity == "warp_points":
        warps = world.get_region("Warp Points")

        warps.add_locations(get_location_names_with_ids([
            "Activate Warp Device - Alumaru Village",
            "Activate Warp Device - Ancient Factory",
            "Activate Warp Device - Ancient Hospital Ruins",
            "Activate Warp Device - Ancient Prison - Moat",
            "Activate Warp Device - Baroy Town",
            "Activate Warp Device - Devour Village",
            "Activate Warp Device - Drill Machine",
            "Activate Warp Device - Forest Camp",
            "Activate Warp Device - Forest of the Dead",
            "Activate Warp Device - Gul Mountains",
            "Activate Warp Device - Jibral Castle Town",
            "Activate Warp Device - Kelaso Village",
            "Activate Warp Device - Lago Village",
            "Activate Warp Device - Lal Mountains Camp",
            "Activate Warp Device - Laser Field",
            "Activate Warp Device - Mecha-Robo Cube",
            "Activate Warp Device - Mural Town",
            "Activate Warp Device - Noluta Village",
            "Activate Warp Device - Pachess Town",
            "Activate Warp Device - Primitive Cube",
            "Activate Warp Device - Primitive Cube - Cauldron Chamber",
            "Activate Warp Device - Sea Cube",
            "Activate Warp Device - Talta Village",
        ]))

    if world.options.warpsanity == "warp_keys":
        warps = world.get_region("Warp Points")

        warps.add_locations(get_location_names_with_ids([
            "Defeat Winking Patroller Boss Reward 0",
            "Defeat Winking Patroller Boss Reward 1",
            "Defeat Winking Patroller Boss Reward 10",
            "Defeat Winking Patroller Boss Reward 11",
            "Defeat Winking Patroller Boss Reward 12",
            "Defeat Winking Patroller Boss Reward 13",
            "Defeat Winking Patroller Boss Reward 14",
            "Defeat Winking Patroller Boss Reward 15",
            "Defeat Winking Patroller Boss Reward 16",
            "Defeat Winking Patroller Boss Reward 17",
            "Defeat Winking Patroller Boss Reward 18",
            "Defeat Winking Patroller Boss Reward 19",
            "Defeat Winking Patroller Boss Reward 2",
            "Defeat Winking Patroller Boss Reward 20",
            "Defeat Winking Patroller Boss Reward 21",
            "Defeat Winking Patroller Boss Reward 22",
            "Defeat Winking Patroller Boss Reward 3",
            "Defeat Winking Patroller Boss Reward 4",
            "Defeat Winking Patroller Boss Reward 5",
            "Defeat Winking Patroller Boss Reward 6",
            "Defeat Winking Patroller Boss Reward 7",
            "Defeat Winking Patroller Boss Reward 8",
            "Defeat Winking Patroller Boss Reward 9",
        ]))

    if world.options.warpsanity == "warp_points_and_keys":
        warps = world.get_region("Warp Points")

        warps.add_locations(get_location_names_with_ids([
            "Activate Warp Device - Alumaru Village",
            "Activate Warp Device - Ancient Factory",
            "Activate Warp Device - Ancient Hospital Ruins",
            "Activate Warp Device - Ancient Prison - Moat",
            "Activate Warp Device - Baroy Town",
            "Activate Warp Device - Devour Village",
            "Activate Warp Device - Drill Machine",
            "Activate Warp Device - Forest Camp",
            "Activate Warp Device - Forest of the Dead",
            "Activate Warp Device - Gul Mountains",
            "Activate Warp Device - Jibral Castle Town",
            "Activate Warp Device - Kelaso Village",
            "Activate Warp Device - Lago Village",
            "Activate Warp Device - Lal Mountains Camp",
            "Activate Warp Device - Laser Field",
            "Activate Warp Device - Mecha-Robo Cube",
            "Activate Warp Device - Mural Town",
            "Activate Warp Device - Noluta Village",
            "Activate Warp Device - Pachess Town",
            "Activate Warp Device - Primitive Cube",
            "Activate Warp Device - Primitive Cube - Cauldron Chamber",
            "Activate Warp Device - Sea Cube",
            "Activate Warp Device - Talta Village",
        ]))

    if world.options.skillsanity == "no_requirements_global":
        class_monk = world.get_region("Class Monk")
        class_assassin = world.get_region("Class Assassin")
        class_white_magic = world.get_region("Class White Magic")
        class_black_magic = world.get_region("Class Black Magic")
        class_sword_master = world.get_region("Class Sword Master")
        class_guardian = world.get_region("Class Guardian")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_support_magic = world.get_region("Class Support Magic")
        class_generalist = world.get_region("Class Generalist")

        class_white_magic.add_locations(get_location_names_with_ids([
            "Class White Magic - Rank 12",
            "Class White Magic - Rank 15",
            "Class White Magic - Rank 18",
            "Class White Magic - Rank 21",
            "Class White Magic - Rank 24",
            "Class White Magic - Rank 27",
            "Class White Magic - Rank 3",
            "Class White Magic - Rank 30",
            "Class White Magic - Rank 33",
            "Class White Magic - Rank 6",
            "Class White Magic - Rank 9",
        ]))
        class_black_magic.add_locations(get_location_names_with_ids([
            "Class Black Magic - Rank 12",
            "Class Black Magic - Rank 16",
            "Class Black Magic - Rank 20",
            "Class Black Magic - Rank 24",
            "Class Black Magic - Rank 28",
            "Class Black Magic - Rank 32",
            "Class Black Magic - Rank 36",
            "Class Black Magic - Rank 4",
            "Class Black Magic - Rank 8",
        ]))
        class_support_magic.add_locations(get_location_names_with_ids([
            "Class Support Magic - Rank 11",
            "Class Support Magic - Rank 15",
            "Class Support Magic - Rank 19",
            "Class Support Magic - Rank 23",
            "Class Support Magic - Rank 27",
            "Class Support Magic - Rank 3",
            "Class Support Magic - Rank 31",
            "Class Support Magic - Rank 35",
            "Class Support Magic - Rank 7",
        ]))
        class_barrier_magic.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Rank 12",
            "Class Barrier Magic - Rank 15",
            "Class Barrier Magic - Rank 18",
            "Class Barrier Magic - Rank 21",
            "Class Barrier Magic - Rank 24",
            "Class Barrier Magic - Rank 27",
            "Class Barrier Magic - Rank 3",
            "Class Barrier Magic - Rank 30",
            "Class Barrier Magic - Rank 50",
            "Class Barrier Magic - Rank 6",
            "Class Barrier Magic - Rank 9",
        ]))
        class_sword_master.add_locations(get_location_names_with_ids([
            "Class Sword Master - Rank 11",
            "Class Sword Master - Rank 14",
            "Class Sword Master - Rank 17",
            "Class Sword Master - Rank 2",
            "Class Sword Master - Rank 20",
            "Class Sword Master - Rank 23",
            "Class Sword Master - Rank 26",
            "Class Sword Master - Rank 29",
            "Class Sword Master - Rank 32",
            "Class Sword Master - Rank 5",
            "Class Sword Master - Rank 8",
        ]))
        class_monk.add_locations(get_location_names_with_ids([
            "Class Monk - Rank 10",
            "Class Monk - Rank 13",
            "Class Monk - Rank 16",
            "Class Monk - Rank 19",
            "Class Monk - Rank 22",
            "Class Monk - Rank 25",
            "Class Monk - Rank 28",
            "Class Monk - Rank 31",
            "Class Monk - Rank 4",
            "Class Monk - Rank 7",
        ]))
        class_guardian.add_locations(get_location_names_with_ids([
            "Class Guardian - Rank 12",
            "Class Guardian - Rank 15",
            "Class Guardian - Rank 18",
            "Class Guardian - Rank 21",
            "Class Guardian - Rank 24",
            "Class Guardian - Rank 27",
            "Class Guardian - Rank 3",
            "Class Guardian - Rank 30",
            "Class Guardian - Rank 33",
            "Class Guardian - Rank 6",
            "Class Guardian - Rank 9",
        ]))
        class_assassin.add_locations(get_location_names_with_ids([
            "Class Assassin - Rank 11",
            "Class Assassin - Rank 14",
            "Class Assassin - Rank 17",
            "Class Assassin - Rank 2",
            "Class Assassin - Rank 20",
            "Class Assassin - Rank 23",
            "Class Assassin - Rank 26",
            "Class Assassin - Rank 29",
            "Class Assassin - Rank 32",
            "Class Assassin - Rank 35",
            "Class Assassin - Rank 5",
            "Class Assassin - Rank 8",
        ]))
        class_generalist.add_locations(get_location_names_with_ids([
            "Class Generalist - Rank 11",
            "Class Generalist - Rank 15",
            "Class Generalist - Rank 18",
            "Class Generalist - Rank 22",
            "Class Generalist - Rank 25",
            "Class Generalist - Rank 29",
            "Class Generalist - Rank 32",
            "Class Generalist - Rank 36",
            "Class Generalist - Rank 4",
            "Class Generalist - Rank 8",
        ]))

    if world.options.skillsanity == "requires_rank_global":
        class_monk = world.get_region("Class Monk")
        class_assassin = world.get_region("Class Assassin")
        class_white_magic = world.get_region("Class White Magic")
        class_black_magic = world.get_region("Class Black Magic")
        class_sword_master = world.get_region("Class Sword Master")
        class_guardian = world.get_region("Class Guardian")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_support_magic = world.get_region("Class Support Magic")
        class_generalist = world.get_region("Class Generalist")

        class_white_magic.add_locations(get_location_names_with_ids([
            "Class White Magic - Rank 12",
            "Class White Magic - Rank 15",
            "Class White Magic - Rank 18",
            "Class White Magic - Rank 21",
            "Class White Magic - Rank 24",
            "Class White Magic - Rank 27",
            "Class White Magic - Rank 3",
            "Class White Magic - Rank 30",
            "Class White Magic - Rank 33",
            "Class White Magic - Rank 6",
            "Class White Magic - Rank 9",
        ]))
        class_black_magic.add_locations(get_location_names_with_ids([
            "Class Black Magic - Rank 12",
            "Class Black Magic - Rank 16",
            "Class Black Magic - Rank 20",
            "Class Black Magic - Rank 24",
            "Class Black Magic - Rank 28",
            "Class Black Magic - Rank 32",
            "Class Black Magic - Rank 36",
            "Class Black Magic - Rank 4",
            "Class Black Magic - Rank 8",
        ]))
        class_support_magic.add_locations(get_location_names_with_ids([
            "Class Support Magic - Rank 11",
            "Class Support Magic - Rank 15",
            "Class Support Magic - Rank 19",
            "Class Support Magic - Rank 23",
            "Class Support Magic - Rank 27",
            "Class Support Magic - Rank 3",
            "Class Support Magic - Rank 31",
            "Class Support Magic - Rank 35",
            "Class Support Magic - Rank 7",
        ]))
        class_barrier_magic.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Rank 12",
            "Class Barrier Magic - Rank 15",
            "Class Barrier Magic - Rank 18",
            "Class Barrier Magic - Rank 21",
            "Class Barrier Magic - Rank 24",
            "Class Barrier Magic - Rank 27",
            "Class Barrier Magic - Rank 3",
            "Class Barrier Magic - Rank 30",
            "Class Barrier Magic - Rank 50",
            "Class Barrier Magic - Rank 6",
            "Class Barrier Magic - Rank 9",
        ]))
        class_sword_master.add_locations(get_location_names_with_ids([
            "Class Sword Master - Rank 11",
            "Class Sword Master - Rank 14",
            "Class Sword Master - Rank 17",
            "Class Sword Master - Rank 2",
            "Class Sword Master - Rank 20",
            "Class Sword Master - Rank 23",
            "Class Sword Master - Rank 26",
            "Class Sword Master - Rank 29",
            "Class Sword Master - Rank 32",
            "Class Sword Master - Rank 5",
            "Class Sword Master - Rank 8",
        ]))
        class_monk.add_locations(get_location_names_with_ids([
            "Class Monk - Rank 10",
            "Class Monk - Rank 13",
            "Class Monk - Rank 16",
            "Class Monk - Rank 19",
            "Class Monk - Rank 22",
            "Class Monk - Rank 25",
            "Class Monk - Rank 28",
            "Class Monk - Rank 31",
            "Class Monk - Rank 4",
            "Class Monk - Rank 7",
        ]))
        class_guardian.add_locations(get_location_names_with_ids([
            "Class Guardian - Rank 12",
            "Class Guardian - Rank 15",
            "Class Guardian - Rank 18",
            "Class Guardian - Rank 21",
            "Class Guardian - Rank 24",
            "Class Guardian - Rank 27",
            "Class Guardian - Rank 3",
            "Class Guardian - Rank 30",
            "Class Guardian - Rank 33",
            "Class Guardian - Rank 6",
            "Class Guardian - Rank 9",
        ]))
        class_assassin.add_locations(get_location_names_with_ids([
            "Class Assassin - Rank 11",
            "Class Assassin - Rank 14",
            "Class Assassin - Rank 17",
            "Class Assassin - Rank 2",
            "Class Assassin - Rank 20",
            "Class Assassin - Rank 23",
            "Class Assassin - Rank 26",
            "Class Assassin - Rank 29",
            "Class Assassin - Rank 32",
            "Class Assassin - Rank 35",
            "Class Assassin - Rank 5",
            "Class Assassin - Rank 8",
        ]))
        class_generalist.add_locations(get_location_names_with_ids([
            "Class Generalist - Rank 11",
            "Class Generalist - Rank 15",
            "Class Generalist - Rank 18",
            "Class Generalist - Rank 22",
            "Class Generalist - Rank 25",
            "Class Generalist - Rank 29",
            "Class Generalist - Rank 32",
            "Class Generalist - Rank 36",
            "Class Generalist - Rank 4",
            "Class Generalist - Rank 8",
        ]))

    if world.options.skillsanity == "no_requirements_per_character":
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")

        class_white_magic_shu.add_locations(get_location_names_with_ids([
            "Class White Magic - Shu - Rank 12",
            "Class White Magic - Shu - Rank 15",
            "Class White Magic - Shu - Rank 18",
            "Class White Magic - Shu - Rank 21",
            "Class White Magic - Shu - Rank 24",
            "Class White Magic - Shu - Rank 27",
            "Class White Magic - Shu - Rank 3",
            "Class White Magic - Shu - Rank 30",
            "Class White Magic - Shu - Rank 33",
            "Class White Magic - Shu - Rank 6",
            "Class White Magic - Shu - Rank 9",
        ]))
        class_white_magic_jiro.add_locations(get_location_names_with_ids([
            "Class White Magic - Jiro - Rank 12",
            "Class White Magic - Jiro - Rank 15",
            "Class White Magic - Jiro - Rank 18",
            "Class White Magic - Jiro - Rank 21",
            "Class White Magic - Jiro - Rank 24",
            "Class White Magic - Jiro - Rank 27",
            "Class White Magic - Jiro - Rank 3",
            "Class White Magic - Jiro - Rank 30",
            "Class White Magic - Jiro - Rank 33",
            "Class White Magic - Jiro - Rank 6",
            "Class White Magic - Jiro - Rank 9",
        ]))
        class_white_magic_kluke.add_locations(get_location_names_with_ids([
            "Class White Magic - Kluke - Rank 12",
            "Class White Magic - Kluke - Rank 15",
            "Class White Magic - Kluke - Rank 18",
            "Class White Magic - Kluke - Rank 21",
            "Class White Magic - Kluke - Rank 24",
            "Class White Magic - Kluke - Rank 27",
            "Class White Magic - Kluke - Rank 3",
            "Class White Magic - Kluke - Rank 30",
            "Class White Magic - Kluke - Rank 33",
            "Class White Magic - Kluke - Rank 6",
            "Class White Magic - Kluke - Rank 9",
        ]))
        class_white_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class White Magic - Marumaro - Rank 12",
            "Class White Magic - Marumaro - Rank 15",
            "Class White Magic - Marumaro - Rank 18",
            "Class White Magic - Marumaro - Rank 21",
            "Class White Magic - Marumaro - Rank 24",
            "Class White Magic - Marumaro - Rank 27",
            "Class White Magic - Marumaro - Rank 3",
            "Class White Magic - Marumaro - Rank 30",
            "Class White Magic - Marumaro - Rank 33",
            "Class White Magic - Marumaro - Rank 6",
            "Class White Magic - Marumaro - Rank 9",
        ]))
        class_white_magic_zola.add_locations(get_location_names_with_ids([
            "Class White Magic - Zola - Rank 12",
            "Class White Magic - Zola - Rank 15",
            "Class White Magic - Zola - Rank 18",
            "Class White Magic - Zola - Rank 21",
            "Class White Magic - Zola - Rank 24",
            "Class White Magic - Zola - Rank 27",
            "Class White Magic - Zola - Rank 3",
            "Class White Magic - Zola - Rank 30",
            "Class White Magic - Zola - Rank 33",
            "Class White Magic - Zola - Rank 6",
            "Class White Magic - Zola - Rank 9",
        ]))
        class_black_magic_shu.add_locations(get_location_names_with_ids([
            "Class Black Magic - Shu - Rank 12",
            "Class Black Magic - Shu - Rank 16",
            "Class Black Magic - Shu - Rank 20",
            "Class Black Magic - Shu - Rank 24",
            "Class Black Magic - Shu - Rank 28",
            "Class Black Magic - Shu - Rank 32",
            "Class Black Magic - Shu - Rank 36",
            "Class Black Magic - Shu - Rank 4",
            "Class Black Magic - Shu - Rank 8",
        ]))
        class_black_magic_jiro.add_locations(get_location_names_with_ids([
            "Class Black Magic - Jiro - Rank 12",
            "Class Black Magic - Jiro - Rank 16",
            "Class Black Magic - Jiro - Rank 20",
            "Class Black Magic - Jiro - Rank 24",
            "Class Black Magic - Jiro - Rank 28",
            "Class Black Magic - Jiro - Rank 32",
            "Class Black Magic - Jiro - Rank 36",
            "Class Black Magic - Jiro - Rank 4",
            "Class Black Magic - Jiro - Rank 8",
        ]))
        class_black_magic_kluke.add_locations(get_location_names_with_ids([
            "Class Black Magic - Kluke - Rank 12",
            "Class Black Magic - Kluke - Rank 16",
            "Class Black Magic - Kluke - Rank 20",
            "Class Black Magic - Kluke - Rank 24",
            "Class Black Magic - Kluke - Rank 28",
            "Class Black Magic - Kluke - Rank 32",
            "Class Black Magic - Kluke - Rank 36",
            "Class Black Magic - Kluke - Rank 4",
            "Class Black Magic - Kluke - Rank 8",
        ]))
        class_black_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class Black Magic - Marumaro - Rank 12",
            "Class Black Magic - Marumaro - Rank 16",
            "Class Black Magic - Marumaro - Rank 20",
            "Class Black Magic - Marumaro - Rank 24",
            "Class Black Magic - Marumaro - Rank 28",
            "Class Black Magic - Marumaro - Rank 32",
            "Class Black Magic - Marumaro - Rank 36",
            "Class Black Magic - Marumaro - Rank 4",
            "Class Black Magic - Marumaro - Rank 8",
        ]))
        class_black_magic_zola.add_locations(get_location_names_with_ids([
            "Class Black Magic - Zola - Rank 12",
            "Class Black Magic - Zola - Rank 16",
            "Class Black Magic - Zola - Rank 20",
            "Class Black Magic - Zola - Rank 24",
            "Class Black Magic - Zola - Rank 28",
            "Class Black Magic - Zola - Rank 32",
            "Class Black Magic - Zola - Rank 36",
            "Class Black Magic - Zola - Rank 4",
            "Class Black Magic - Zola - Rank 8",
        ]))
        class_support_magic_shu.add_locations(get_location_names_with_ids([
            "Class Support Magic - Shu - Rank 11",
            "Class Support Magic - Shu - Rank 15",
            "Class Support Magic - Shu - Rank 19",
            "Class Support Magic - Shu - Rank 23",
            "Class Support Magic - Shu - Rank 27",
            "Class Support Magic - Shu - Rank 3",
            "Class Support Magic - Shu - Rank 31",
            "Class Support Magic - Shu - Rank 35",
            "Class Support Magic - Shu - Rank 7",
        ]))
        class_support_magic_jiro.add_locations(get_location_names_with_ids([
            "Class Support Magic - Jiro - Rank 11",
            "Class Support Magic - Jiro - Rank 15",
            "Class Support Magic - Jiro - Rank 19",
            "Class Support Magic - Jiro - Rank 23",
            "Class Support Magic - Jiro - Rank 27",
            "Class Support Magic - Jiro - Rank 3",
            "Class Support Magic - Jiro - Rank 31",
            "Class Support Magic - Jiro - Rank 35",
            "Class Support Magic - Jiro - Rank 7",
        ]))
        class_support_magic_kluke.add_locations(get_location_names_with_ids([
            "Class Support Magic - Kluke - Rank 11",
            "Class Support Magic - Kluke - Rank 15",
            "Class Support Magic - Kluke - Rank 19",
            "Class Support Magic - Kluke - Rank 23",
            "Class Support Magic - Kluke - Rank 27",
            "Class Support Magic - Kluke - Rank 3",
            "Class Support Magic - Kluke - Rank 31",
            "Class Support Magic - Kluke - Rank 35",
            "Class Support Magic - Kluke - Rank 7",
        ]))
        class_support_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class Support Magic - Marumaro - Rank 11",
            "Class Support Magic - Marumaro - Rank 15",
            "Class Support Magic - Marumaro - Rank 19",
            "Class Support Magic - Marumaro - Rank 23",
            "Class Support Magic - Marumaro - Rank 27",
            "Class Support Magic - Marumaro - Rank 3",
            "Class Support Magic - Marumaro - Rank 31",
            "Class Support Magic - Marumaro - Rank 35",
            "Class Support Magic - Marumaro - Rank 7",
        ]))
        class_support_magic_zola.add_locations(get_location_names_with_ids([
            "Class Support Magic - Zola - Rank 11",
            "Class Support Magic - Zola - Rank 15",
            "Class Support Magic - Zola - Rank 19",
            "Class Support Magic - Zola - Rank 23",
            "Class Support Magic - Zola - Rank 27",
            "Class Support Magic - Zola - Rank 3",
            "Class Support Magic - Zola - Rank 31",
            "Class Support Magic - Zola - Rank 35",
            "Class Support Magic - Zola - Rank 7",
        ]))
        class_barrier_magic_shu.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Shu - Rank 12",
            "Class Barrier Magic - Shu - Rank 15",
            "Class Barrier Magic - Shu - Rank 18",
            "Class Barrier Magic - Shu - Rank 21",
            "Class Barrier Magic - Shu - Rank 24",
            "Class Barrier Magic - Shu - Rank 27",
            "Class Barrier Magic - Shu - Rank 3",
            "Class Barrier Magic - Shu - Rank 30",
            "Class Barrier Magic - Shu - Rank 50",
            "Class Barrier Magic - Shu - Rank 6",
            "Class Barrier Magic - Shu - Rank 9",
        ]))
        class_barrier_magic_jiro.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Jiro - Rank 12",
            "Class Barrier Magic - Jiro - Rank 15",
            "Class Barrier Magic - Jiro - Rank 18",
            "Class Barrier Magic - Jiro - Rank 21",
            "Class Barrier Magic - Jiro - Rank 24",
            "Class Barrier Magic - Jiro - Rank 27",
            "Class Barrier Magic - Jiro - Rank 3",
            "Class Barrier Magic - Jiro - Rank 30",
            "Class Barrier Magic - Jiro - Rank 50",
            "Class Barrier Magic - Jiro - Rank 6",
            "Class Barrier Magic - Jiro - Rank 9",
        ]))
        class_barrier_magic_kluke.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Kluke - Rank 12",
            "Class Barrier Magic - Kluke - Rank 15",
            "Class Barrier Magic - Kluke - Rank 18",
            "Class Barrier Magic - Kluke - Rank 21",
            "Class Barrier Magic - Kluke - Rank 24",
            "Class Barrier Magic - Kluke - Rank 27",
            "Class Barrier Magic - Kluke - Rank 3",
            "Class Barrier Magic - Kluke - Rank 30",
            "Class Barrier Magic - Kluke - Rank 50",
            "Class Barrier Magic - Kluke - Rank 6",
            "Class Barrier Magic - Kluke - Rank 9",
        ]))
        class_barrier_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Marumaro - Rank 12",
            "Class Barrier Magic - Marumaro - Rank 15",
            "Class Barrier Magic - Marumaro - Rank 18",
            "Class Barrier Magic - Marumaro - Rank 21",
            "Class Barrier Magic - Marumaro - Rank 24",
            "Class Barrier Magic - Marumaro - Rank 27",
            "Class Barrier Magic - Marumaro - Rank 3",
            "Class Barrier Magic - Marumaro - Rank 30",
            "Class Barrier Magic - Marumaro - Rank 50",
            "Class Barrier Magic - Marumaro - Rank 6",
            "Class Barrier Magic - Marumaro - Rank 9",
        ]))
        class_barrier_magic_zola.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Zola - Rank 12",
            "Class Barrier Magic - Zola - Rank 15",
            "Class Barrier Magic - Zola - Rank 18",
            "Class Barrier Magic - Zola - Rank 21",
            "Class Barrier Magic - Zola - Rank 24",
            "Class Barrier Magic - Zola - Rank 27",
            "Class Barrier Magic - Zola - Rank 3",
            "Class Barrier Magic - Zola - Rank 30",
            "Class Barrier Magic - Zola - Rank 50",
            "Class Barrier Magic - Zola - Rank 6",
            "Class Barrier Magic - Zola - Rank 9",
        ]))
        class_sword_master_shu.add_locations(get_location_names_with_ids([
            "Class Sword Master - Shu - Rank 11",
            "Class Sword Master - Shu - Rank 14",
            "Class Sword Master - Shu - Rank 17",
            "Class Sword Master - Shu - Rank 2",
            "Class Sword Master - Shu - Rank 20",
            "Class Sword Master - Shu - Rank 23",
            "Class Sword Master - Shu - Rank 26",
            "Class Sword Master - Shu - Rank 29",
            "Class Sword Master - Shu - Rank 32",
            "Class Sword Master - Shu - Rank 5",
            "Class Sword Master - Shu - Rank 8",
        ]))
        class_sword_master_jiro.add_locations(get_location_names_with_ids([
            "Class Sword Master - Jiro - Rank 11",
            "Class Sword Master - Jiro - Rank 14",
            "Class Sword Master - Jiro - Rank 17",
            "Class Sword Master - Jiro - Rank 2",
            "Class Sword Master - Jiro - Rank 20",
            "Class Sword Master - Jiro - Rank 23",
            "Class Sword Master - Jiro - Rank 26",
            "Class Sword Master - Jiro - Rank 29",
            "Class Sword Master - Jiro - Rank 32",
            "Class Sword Master - Jiro - Rank 5",
            "Class Sword Master - Jiro - Rank 8",
        ]))
        class_sword_master_kluke.add_locations(get_location_names_with_ids([
            "Class Sword Master - Kluke - Rank 11",
            "Class Sword Master - Kluke - Rank 14",
            "Class Sword Master - Kluke - Rank 17",
            "Class Sword Master - Kluke - Rank 2",
            "Class Sword Master - Kluke - Rank 20",
            "Class Sword Master - Kluke - Rank 23",
            "Class Sword Master - Kluke - Rank 26",
            "Class Sword Master - Kluke - Rank 29",
            "Class Sword Master - Kluke - Rank 32",
            "Class Sword Master - Kluke - Rank 5",
            "Class Sword Master - Kluke - Rank 8",
        ]))
        class_sword_master_marumaro.add_locations(get_location_names_with_ids([
            "Class Sword Master - Marumaro - Rank 11",
            "Class Sword Master - Marumaro - Rank 14",
            "Class Sword Master - Marumaro - Rank 17",
            "Class Sword Master - Marumaro - Rank 2",
            "Class Sword Master - Marumaro - Rank 20",
            "Class Sword Master - Marumaro - Rank 23",
            "Class Sword Master - Marumaro - Rank 26",
            "Class Sword Master - Marumaro - Rank 29",
            "Class Sword Master - Marumaro - Rank 32",
            "Class Sword Master - Marumaro - Rank 5",
            "Class Sword Master - Marumaro - Rank 8",
        ]))
        class_sword_master_zola.add_locations(get_location_names_with_ids([
            "Class Sword Master - Zola - Rank 11",
            "Class Sword Master - Zola - Rank 14",
            "Class Sword Master - Zola - Rank 17",
            "Class Sword Master - Zola - Rank 2",
            "Class Sword Master - Zola - Rank 20",
            "Class Sword Master - Zola - Rank 23",
            "Class Sword Master - Zola - Rank 26",
            "Class Sword Master - Zola - Rank 29",
            "Class Sword Master - Zola - Rank 32",
            "Class Sword Master - Zola - Rank 5",
            "Class Sword Master - Zola - Rank 8",
        ]))
        class_monk_shu.add_locations(get_location_names_with_ids([
            "Class Monk - Shu - Rank 10",
            "Class Monk - Shu - Rank 13",
            "Class Monk - Shu - Rank 16",
            "Class Monk - Shu - Rank 19",
            "Class Monk - Shu - Rank 22",
            "Class Monk - Shu - Rank 25",
            "Class Monk - Shu - Rank 28",
            "Class Monk - Shu - Rank 31",
            "Class Monk - Shu - Rank 4",
            "Class Monk - Shu - Rank 7",
        ]))
        class_monk_jiro.add_locations(get_location_names_with_ids([
            "Class Monk - Jiro - Rank 10",
            "Class Monk - Jiro - Rank 13",
            "Class Monk - Jiro - Rank 16",
            "Class Monk - Jiro - Rank 19",
            "Class Monk - Jiro - Rank 22",
            "Class Monk - Jiro - Rank 25",
            "Class Monk - Jiro - Rank 28",
            "Class Monk - Jiro - Rank 31",
            "Class Monk - Jiro - Rank 4",
            "Class Monk - Jiro - Rank 7",
        ]))
        class_monk_kluke.add_locations(get_location_names_with_ids([
            "Class Monk - Kluke - Rank 10",
            "Class Monk - Kluke - Rank 13",
            "Class Monk - Kluke - Rank 16",
            "Class Monk - Kluke - Rank 19",
            "Class Monk - Kluke - Rank 22",
            "Class Monk - Kluke - Rank 25",
            "Class Monk - Kluke - Rank 28",
            "Class Monk - Kluke - Rank 31",
            "Class Monk - Kluke - Rank 4",
            "Class Monk - Kluke - Rank 7",
        ]))
        class_monk_marumaro.add_locations(get_location_names_with_ids([
            "Class Monk - Marumaro - Rank 10",
            "Class Monk - Marumaro - Rank 13",
            "Class Monk - Marumaro - Rank 16",
            "Class Monk - Marumaro - Rank 19",
            "Class Monk - Marumaro - Rank 22",
            "Class Monk - Marumaro - Rank 25",
            "Class Monk - Marumaro - Rank 28",
            "Class Monk - Marumaro - Rank 31",
            "Class Monk - Marumaro - Rank 4",
            "Class Monk - Marumaro - Rank 7",
        ]))
        class_monk_zola.add_locations(get_location_names_with_ids([
            "Class Monk - Zola - Rank 10",
            "Class Monk - Zola - Rank 13",
            "Class Monk - Zola - Rank 16",
            "Class Monk - Zola - Rank 19",
            "Class Monk - Zola - Rank 22",
            "Class Monk - Zola - Rank 25",
            "Class Monk - Zola - Rank 28",
            "Class Monk - Zola - Rank 31",
            "Class Monk - Zola - Rank 4",
            "Class Monk - Zola - Rank 7",
        ]))
        class_guardian_shu.add_locations(get_location_names_with_ids([
            "Class Guardian - Shu - Rank 12",
            "Class Guardian - Shu - Rank 15",
            "Class Guardian - Shu - Rank 18",
            "Class Guardian - Shu - Rank 21",
            "Class Guardian - Shu - Rank 24",
            "Class Guardian - Shu - Rank 27",
            "Class Guardian - Shu - Rank 3",
            "Class Guardian - Shu - Rank 30",
            "Class Guardian - Shu - Rank 33",
            "Class Guardian - Shu - Rank 6",
            "Class Guardian - Shu - Rank 9",
        ]))
        class_guardian_jiro.add_locations(get_location_names_with_ids([
            "Class Guardian - Jiro - Rank 12",
            "Class Guardian - Jiro - Rank 15",
            "Class Guardian - Jiro - Rank 18",
            "Class Guardian - Jiro - Rank 21",
            "Class Guardian - Jiro - Rank 24",
            "Class Guardian - Jiro - Rank 27",
            "Class Guardian - Jiro - Rank 3",
            "Class Guardian - Jiro - Rank 30",
            "Class Guardian - Jiro - Rank 33",
            "Class Guardian - Jiro - Rank 6",
            "Class Guardian - Jiro - Rank 9",
        ]))
        class_guardian_kluke.add_locations(get_location_names_with_ids([
            "Class Guardian - Kluke - Rank 12",
            "Class Guardian - Kluke - Rank 15",
            "Class Guardian - Kluke - Rank 18",
            "Class Guardian - Kluke - Rank 21",
            "Class Guardian - Kluke - Rank 24",
            "Class Guardian - Kluke - Rank 27",
            "Class Guardian - Kluke - Rank 3",
            "Class Guardian - Kluke - Rank 30",
            "Class Guardian - Kluke - Rank 33",
            "Class Guardian - Kluke - Rank 6",
            "Class Guardian - Kluke - Rank 9",
        ]))
        class_guardian_marumaro.add_locations(get_location_names_with_ids([
            "Class Guardian - Marumaro - Rank 12",
            "Class Guardian - Marumaro - Rank 15",
            "Class Guardian - Marumaro - Rank 18",
            "Class Guardian - Marumaro - Rank 21",
            "Class Guardian - Marumaro - Rank 24",
            "Class Guardian - Marumaro - Rank 27",
            "Class Guardian - Marumaro - Rank 3",
            "Class Guardian - Marumaro - Rank 30",
            "Class Guardian - Marumaro - Rank 33",
            "Class Guardian - Marumaro - Rank 6",
            "Class Guardian - Marumaro - Rank 9",
        ]))
        class_guardian_zola.add_locations(get_location_names_with_ids([
            "Class Guardian - Zola - Rank 12",
            "Class Guardian - Zola - Rank 15",
            "Class Guardian - Zola - Rank 18",
            "Class Guardian - Zola - Rank 21",
            "Class Guardian - Zola - Rank 24",
            "Class Guardian - Zola - Rank 27",
            "Class Guardian - Zola - Rank 3",
            "Class Guardian - Zola - Rank 30",
            "Class Guardian - Zola - Rank 33",
            "Class Guardian - Zola - Rank 6",
            "Class Guardian - Zola - Rank 9",
        ]))
        class_assassin_shu.add_locations(get_location_names_with_ids([
            "Class Assassin - Shu - Rank 11",
            "Class Assassin - Shu - Rank 14",
            "Class Assassin - Shu - Rank 17",
            "Class Assassin - Shu - Rank 2",
            "Class Assassin - Shu - Rank 20",
            "Class Assassin - Shu - Rank 23",
            "Class Assassin - Shu - Rank 26",
            "Class Assassin - Shu - Rank 29",
            "Class Assassin - Shu - Rank 32",
            "Class Assassin - Shu - Rank 35",
            "Class Assassin - Shu - Rank 5",
            "Class Assassin - Shu - Rank 8",
        ]))
        class_assassin_jiro.add_locations(get_location_names_with_ids([
            "Class Assassin - Jiro - Rank 11",
            "Class Assassin - Jiro - Rank 14",
            "Class Assassin - Jiro - Rank 17",
            "Class Assassin - Jiro - Rank 2",
            "Class Assassin - Jiro - Rank 20",
            "Class Assassin - Jiro - Rank 23",
            "Class Assassin - Jiro - Rank 26",
            "Class Assassin - Jiro - Rank 29",
            "Class Assassin - Jiro - Rank 32",
            "Class Assassin - Jiro - Rank 35",
            "Class Assassin - Jiro - Rank 5",
            "Class Assassin - Jiro - Rank 8",
        ]))
        class_assassin_kluke.add_locations(get_location_names_with_ids([
            "Class Assassin - Kluke - Rank 11",
            "Class Assassin - Kluke - Rank 14",
            "Class Assassin - Kluke - Rank 17",
            "Class Assassin - Kluke - Rank 2",
            "Class Assassin - Kluke - Rank 20",
            "Class Assassin - Kluke - Rank 23",
            "Class Assassin - Kluke - Rank 26",
            "Class Assassin - Kluke - Rank 29",
            "Class Assassin - Kluke - Rank 32",
            "Class Assassin - Kluke - Rank 35",
            "Class Assassin - Kluke - Rank 5",
            "Class Assassin - Kluke - Rank 8",
        ]))
        class_assassin_marumaro.add_locations(get_location_names_with_ids([
            "Class Assassin - Marumaro - Rank 11",
            "Class Assassin - Marumaro - Rank 14",
            "Class Assassin - Marumaro - Rank 17",
            "Class Assassin - Marumaro - Rank 2",
            "Class Assassin - Marumaro - Rank 20",
            "Class Assassin - Marumaro - Rank 23",
            "Class Assassin - Marumaro - Rank 26",
            "Class Assassin - Marumaro - Rank 29",
            "Class Assassin - Marumaro - Rank 32",
            "Class Assassin - Marumaro - Rank 35",
            "Class Assassin - Marumaro - Rank 5",
            "Class Assassin - Marumaro - Rank 8",
        ]))
        class_assassin_zola.add_locations(get_location_names_with_ids([
            "Class Assassin - Zola - Rank 11",
            "Class Assassin - Zola - Rank 14",
            "Class Assassin - Zola - Rank 17",
            "Class Assassin - Zola - Rank 2",
            "Class Assassin - Zola - Rank 20",
            "Class Assassin - Zola - Rank 23",
            "Class Assassin - Zola - Rank 26",
            "Class Assassin - Zola - Rank 29",
            "Class Assassin - Zola - Rank 32",
            "Class Assassin - Zola - Rank 35",
            "Class Assassin - Zola - Rank 5",
            "Class Assassin - Zola - Rank 8",
        ]))
        class_generalist_shu.add_locations(get_location_names_with_ids([
            "Class Generalist - Shu - Rank 11",
            "Class Generalist - Shu - Rank 15",
            "Class Generalist - Shu - Rank 18",
            "Class Generalist - Shu - Rank 22",
            "Class Generalist - Shu - Rank 25",
            "Class Generalist - Shu - Rank 29",
            "Class Generalist - Shu - Rank 32",
            "Class Generalist - Shu - Rank 36",
            "Class Generalist - Shu - Rank 4",
            "Class Generalist - Shu - Rank 8",
        ]))
        class_generalist_jiro.add_locations(get_location_names_with_ids([
            "Class Generalist - Jiro - Rank 11",
            "Class Generalist - Jiro - Rank 15",
            "Class Generalist - Jiro - Rank 18",
            "Class Generalist - Jiro - Rank 22",
            "Class Generalist - Jiro - Rank 25",
            "Class Generalist - Jiro - Rank 29",
            "Class Generalist - Jiro - Rank 32",
            "Class Generalist - Jiro - Rank 36",
            "Class Generalist - Jiro - Rank 4",
            "Class Generalist - Jiro - Rank 8",
        ]))
        class_generalist_kluke.add_locations(get_location_names_with_ids([
            "Class Generalist - Kluke - Rank 11",
            "Class Generalist - Kluke - Rank 15",
            "Class Generalist - Kluke - Rank 18",
            "Class Generalist - Kluke - Rank 22",
            "Class Generalist - Kluke - Rank 25",
            "Class Generalist - Kluke - Rank 29",
            "Class Generalist - Kluke - Rank 32",
            "Class Generalist - Kluke - Rank 36",
            "Class Generalist - Kluke - Rank 4",
            "Class Generalist - Kluke - Rank 8",
        ]))
        class_generalist_marumaro.add_locations(get_location_names_with_ids([
            "Class Generalist - Marumaro - Rank 11",
            "Class Generalist - Marumaro - Rank 15",
            "Class Generalist - Marumaro - Rank 18",
            "Class Generalist - Marumaro - Rank 22",
            "Class Generalist - Marumaro - Rank 25",
            "Class Generalist - Marumaro - Rank 29",
            "Class Generalist - Marumaro - Rank 32",
            "Class Generalist - Marumaro - Rank 36",
            "Class Generalist - Marumaro - Rank 4",
            "Class Generalist - Marumaro - Rank 8",
        ]))
        class_generalist_zola.add_locations(get_location_names_with_ids([
            "Class Generalist - Zola - Rank 11",
            "Class Generalist - Zola - Rank 15",
            "Class Generalist - Zola - Rank 18",
            "Class Generalist - Zola - Rank 22",
            "Class Generalist - Zola - Rank 25",
            "Class Generalist - Zola - Rank 29",
            "Class Generalist - Zola - Rank 32",
            "Class Generalist - Zola - Rank 36",
            "Class Generalist - Zola - Rank 4",
            "Class Generalist - Zola - Rank 8",
        ]))

    if world.options.skillsanity == "requires_rank_per_character":
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")

        class_white_magic_shu.add_locations(get_location_names_with_ids([
            "Class White Magic - Shu - Rank 12",
            "Class White Magic - Shu - Rank 15",
            "Class White Magic - Shu - Rank 18",
            "Class White Magic - Shu - Rank 21",
            "Class White Magic - Shu - Rank 24",
            "Class White Magic - Shu - Rank 27",
            "Class White Magic - Shu - Rank 3",
            "Class White Magic - Shu - Rank 30",
            "Class White Magic - Shu - Rank 33",
            "Class White Magic - Shu - Rank 6",
            "Class White Magic - Shu - Rank 9",
        ]))
        class_white_magic_jiro.add_locations(get_location_names_with_ids([
            "Class White Magic - Jiro - Rank 12",
            "Class White Magic - Jiro - Rank 15",
            "Class White Magic - Jiro - Rank 18",
            "Class White Magic - Jiro - Rank 21",
            "Class White Magic - Jiro - Rank 24",
            "Class White Magic - Jiro - Rank 27",
            "Class White Magic - Jiro - Rank 3",
            "Class White Magic - Jiro - Rank 30",
            "Class White Magic - Jiro - Rank 33",
            "Class White Magic - Jiro - Rank 6",
            "Class White Magic - Jiro - Rank 9",
        ]))
        class_white_magic_kluke.add_locations(get_location_names_with_ids([
            "Class White Magic - Kluke - Rank 12",
            "Class White Magic - Kluke - Rank 15",
            "Class White Magic - Kluke - Rank 18",
            "Class White Magic - Kluke - Rank 21",
            "Class White Magic - Kluke - Rank 24",
            "Class White Magic - Kluke - Rank 27",
            "Class White Magic - Kluke - Rank 3",
            "Class White Magic - Kluke - Rank 30",
            "Class White Magic - Kluke - Rank 33",
            "Class White Magic - Kluke - Rank 6",
            "Class White Magic - Kluke - Rank 9",
        ]))
        class_white_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class White Magic - Marumaro - Rank 12",
            "Class White Magic - Marumaro - Rank 15",
            "Class White Magic - Marumaro - Rank 18",
            "Class White Magic - Marumaro - Rank 21",
            "Class White Magic - Marumaro - Rank 24",
            "Class White Magic - Marumaro - Rank 27",
            "Class White Magic - Marumaro - Rank 3",
            "Class White Magic - Marumaro - Rank 30",
            "Class White Magic - Marumaro - Rank 33",
            "Class White Magic - Marumaro - Rank 6",
            "Class White Magic - Marumaro - Rank 9",
        ]))
        class_white_magic_zola.add_locations(get_location_names_with_ids([
            "Class White Magic - Zola - Rank 12",
            "Class White Magic - Zola - Rank 15",
            "Class White Magic - Zola - Rank 18",
            "Class White Magic - Zola - Rank 21",
            "Class White Magic - Zola - Rank 24",
            "Class White Magic - Zola - Rank 27",
            "Class White Magic - Zola - Rank 3",
            "Class White Magic - Zola - Rank 30",
            "Class White Magic - Zola - Rank 33",
            "Class White Magic - Zola - Rank 6",
            "Class White Magic - Zola - Rank 9",
        ]))
        class_black_magic_shu.add_locations(get_location_names_with_ids([
            "Class Black Magic - Shu - Rank 12",
            "Class Black Magic - Shu - Rank 16",
            "Class Black Magic - Shu - Rank 20",
            "Class Black Magic - Shu - Rank 24",
            "Class Black Magic - Shu - Rank 28",
            "Class Black Magic - Shu - Rank 32",
            "Class Black Magic - Shu - Rank 36",
            "Class Black Magic - Shu - Rank 4",
            "Class Black Magic - Shu - Rank 8",
        ]))
        class_black_magic_jiro.add_locations(get_location_names_with_ids([
            "Class Black Magic - Jiro - Rank 12",
            "Class Black Magic - Jiro - Rank 16",
            "Class Black Magic - Jiro - Rank 20",
            "Class Black Magic - Jiro - Rank 24",
            "Class Black Magic - Jiro - Rank 28",
            "Class Black Magic - Jiro - Rank 32",
            "Class Black Magic - Jiro - Rank 36",
            "Class Black Magic - Jiro - Rank 4",
            "Class Black Magic - Jiro - Rank 8",
        ]))
        class_black_magic_kluke.add_locations(get_location_names_with_ids([
            "Class Black Magic - Kluke - Rank 12",
            "Class Black Magic - Kluke - Rank 16",
            "Class Black Magic - Kluke - Rank 20",
            "Class Black Magic - Kluke - Rank 24",
            "Class Black Magic - Kluke - Rank 28",
            "Class Black Magic - Kluke - Rank 32",
            "Class Black Magic - Kluke - Rank 36",
            "Class Black Magic - Kluke - Rank 4",
            "Class Black Magic - Kluke - Rank 8",
        ]))
        class_black_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class Black Magic - Marumaro - Rank 12",
            "Class Black Magic - Marumaro - Rank 16",
            "Class Black Magic - Marumaro - Rank 20",
            "Class Black Magic - Marumaro - Rank 24",
            "Class Black Magic - Marumaro - Rank 28",
            "Class Black Magic - Marumaro - Rank 32",
            "Class Black Magic - Marumaro - Rank 36",
            "Class Black Magic - Marumaro - Rank 4",
            "Class Black Magic - Marumaro - Rank 8",
        ]))
        class_black_magic_zola.add_locations(get_location_names_with_ids([
            "Class Black Magic - Zola - Rank 12",
            "Class Black Magic - Zola - Rank 16",
            "Class Black Magic - Zola - Rank 20",
            "Class Black Magic - Zola - Rank 24",
            "Class Black Magic - Zola - Rank 28",
            "Class Black Magic - Zola - Rank 32",
            "Class Black Magic - Zola - Rank 36",
            "Class Black Magic - Zola - Rank 4",
            "Class Black Magic - Zola - Rank 8",
        ]))
        class_support_magic_shu.add_locations(get_location_names_with_ids([
            "Class Support Magic - Shu - Rank 11",
            "Class Support Magic - Shu - Rank 15",
            "Class Support Magic - Shu - Rank 19",
            "Class Support Magic - Shu - Rank 23",
            "Class Support Magic - Shu - Rank 27",
            "Class Support Magic - Shu - Rank 3",
            "Class Support Magic - Shu - Rank 31",
            "Class Support Magic - Shu - Rank 35",
            "Class Support Magic - Shu - Rank 7",
        ]))
        class_support_magic_jiro.add_locations(get_location_names_with_ids([
            "Class Support Magic - Jiro - Rank 11",
            "Class Support Magic - Jiro - Rank 15",
            "Class Support Magic - Jiro - Rank 19",
            "Class Support Magic - Jiro - Rank 23",
            "Class Support Magic - Jiro - Rank 27",
            "Class Support Magic - Jiro - Rank 3",
            "Class Support Magic - Jiro - Rank 31",
            "Class Support Magic - Jiro - Rank 35",
            "Class Support Magic - Jiro - Rank 7",
        ]))
        class_support_magic_kluke.add_locations(get_location_names_with_ids([
            "Class Support Magic - Kluke - Rank 11",
            "Class Support Magic - Kluke - Rank 15",
            "Class Support Magic - Kluke - Rank 19",
            "Class Support Magic - Kluke - Rank 23",
            "Class Support Magic - Kluke - Rank 27",
            "Class Support Magic - Kluke - Rank 3",
            "Class Support Magic - Kluke - Rank 31",
            "Class Support Magic - Kluke - Rank 35",
            "Class Support Magic - Kluke - Rank 7",
        ]))
        class_support_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class Support Magic - Marumaro - Rank 11",
            "Class Support Magic - Marumaro - Rank 15",
            "Class Support Magic - Marumaro - Rank 19",
            "Class Support Magic - Marumaro - Rank 23",
            "Class Support Magic - Marumaro - Rank 27",
            "Class Support Magic - Marumaro - Rank 3",
            "Class Support Magic - Marumaro - Rank 31",
            "Class Support Magic - Marumaro - Rank 35",
            "Class Support Magic - Marumaro - Rank 7",
        ]))
        class_support_magic_zola.add_locations(get_location_names_with_ids([
            "Class Support Magic - Zola - Rank 11",
            "Class Support Magic - Zola - Rank 15",
            "Class Support Magic - Zola - Rank 19",
            "Class Support Magic - Zola - Rank 23",
            "Class Support Magic - Zola - Rank 27",
            "Class Support Magic - Zola - Rank 3",
            "Class Support Magic - Zola - Rank 31",
            "Class Support Magic - Zola - Rank 35",
            "Class Support Magic - Zola - Rank 7",
        ]))
        class_barrier_magic_shu.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Shu - Rank 12",
            "Class Barrier Magic - Shu - Rank 15",
            "Class Barrier Magic - Shu - Rank 18",
            "Class Barrier Magic - Shu - Rank 21",
            "Class Barrier Magic - Shu - Rank 24",
            "Class Barrier Magic - Shu - Rank 27",
            "Class Barrier Magic - Shu - Rank 3",
            "Class Barrier Magic - Shu - Rank 30",
            "Class Barrier Magic - Shu - Rank 50",
            "Class Barrier Magic - Shu - Rank 6",
            "Class Barrier Magic - Shu - Rank 9",
        ]))
        class_barrier_magic_jiro.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Jiro - Rank 12",
            "Class Barrier Magic - Jiro - Rank 15",
            "Class Barrier Magic - Jiro - Rank 18",
            "Class Barrier Magic - Jiro - Rank 21",
            "Class Barrier Magic - Jiro - Rank 24",
            "Class Barrier Magic - Jiro - Rank 27",
            "Class Barrier Magic - Jiro - Rank 3",
            "Class Barrier Magic - Jiro - Rank 30",
            "Class Barrier Magic - Jiro - Rank 50",
            "Class Barrier Magic - Jiro - Rank 6",
            "Class Barrier Magic - Jiro - Rank 9",
        ]))
        class_barrier_magic_kluke.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Kluke - Rank 12",
            "Class Barrier Magic - Kluke - Rank 15",
            "Class Barrier Magic - Kluke - Rank 18",
            "Class Barrier Magic - Kluke - Rank 21",
            "Class Barrier Magic - Kluke - Rank 24",
            "Class Barrier Magic - Kluke - Rank 27",
            "Class Barrier Magic - Kluke - Rank 3",
            "Class Barrier Magic - Kluke - Rank 30",
            "Class Barrier Magic - Kluke - Rank 50",
            "Class Barrier Magic - Kluke - Rank 6",
            "Class Barrier Magic - Kluke - Rank 9",
        ]))
        class_barrier_magic_marumaro.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Marumaro - Rank 12",
            "Class Barrier Magic - Marumaro - Rank 15",
            "Class Barrier Magic - Marumaro - Rank 18",
            "Class Barrier Magic - Marumaro - Rank 21",
            "Class Barrier Magic - Marumaro - Rank 24",
            "Class Barrier Magic - Marumaro - Rank 27",
            "Class Barrier Magic - Marumaro - Rank 3",
            "Class Barrier Magic - Marumaro - Rank 30",
            "Class Barrier Magic - Marumaro - Rank 50",
            "Class Barrier Magic - Marumaro - Rank 6",
            "Class Barrier Magic - Marumaro - Rank 9",
        ]))
        class_barrier_magic_zola.add_locations(get_location_names_with_ids([
            "Class Barrier Magic - Zola - Rank 12",
            "Class Barrier Magic - Zola - Rank 15",
            "Class Barrier Magic - Zola - Rank 18",
            "Class Barrier Magic - Zola - Rank 21",
            "Class Barrier Magic - Zola - Rank 24",
            "Class Barrier Magic - Zola - Rank 27",
            "Class Barrier Magic - Zola - Rank 3",
            "Class Barrier Magic - Zola - Rank 30",
            "Class Barrier Magic - Zola - Rank 50",
            "Class Barrier Magic - Zola - Rank 6",
            "Class Barrier Magic - Zola - Rank 9",
        ]))
        class_sword_master_shu.add_locations(get_location_names_with_ids([
            "Class Sword Master - Shu - Rank 11",
            "Class Sword Master - Shu - Rank 14",
            "Class Sword Master - Shu - Rank 17",
            "Class Sword Master - Shu - Rank 2",
            "Class Sword Master - Shu - Rank 20",
            "Class Sword Master - Shu - Rank 23",
            "Class Sword Master - Shu - Rank 26",
            "Class Sword Master - Shu - Rank 29",
            "Class Sword Master - Shu - Rank 32",
            "Class Sword Master - Shu - Rank 5",
            "Class Sword Master - Shu - Rank 8",
        ]))
        class_sword_master_jiro.add_locations(get_location_names_with_ids([
            "Class Sword Master - Jiro - Rank 11",
            "Class Sword Master - Jiro - Rank 14",
            "Class Sword Master - Jiro - Rank 17",
            "Class Sword Master - Jiro - Rank 2",
            "Class Sword Master - Jiro - Rank 20",
            "Class Sword Master - Jiro - Rank 23",
            "Class Sword Master - Jiro - Rank 26",
            "Class Sword Master - Jiro - Rank 29",
            "Class Sword Master - Jiro - Rank 32",
            "Class Sword Master - Jiro - Rank 5",
            "Class Sword Master - Jiro - Rank 8",
        ]))
        class_sword_master_kluke.add_locations(get_location_names_with_ids([
            "Class Sword Master - Kluke - Rank 11",
            "Class Sword Master - Kluke - Rank 14",
            "Class Sword Master - Kluke - Rank 17",
            "Class Sword Master - Kluke - Rank 2",
            "Class Sword Master - Kluke - Rank 20",
            "Class Sword Master - Kluke - Rank 23",
            "Class Sword Master - Kluke - Rank 26",
            "Class Sword Master - Kluke - Rank 29",
            "Class Sword Master - Kluke - Rank 32",
            "Class Sword Master - Kluke - Rank 5",
            "Class Sword Master - Kluke - Rank 8",
        ]))
        class_sword_master_marumaro.add_locations(get_location_names_with_ids([
            "Class Sword Master - Marumaro - Rank 11",
            "Class Sword Master - Marumaro - Rank 14",
            "Class Sword Master - Marumaro - Rank 17",
            "Class Sword Master - Marumaro - Rank 2",
            "Class Sword Master - Marumaro - Rank 20",
            "Class Sword Master - Marumaro - Rank 23",
            "Class Sword Master - Marumaro - Rank 26",
            "Class Sword Master - Marumaro - Rank 29",
            "Class Sword Master - Marumaro - Rank 32",
            "Class Sword Master - Marumaro - Rank 5",
            "Class Sword Master - Marumaro - Rank 8",
        ]))
        class_sword_master_zola.add_locations(get_location_names_with_ids([
            "Class Sword Master - Zola - Rank 11",
            "Class Sword Master - Zola - Rank 14",
            "Class Sword Master - Zola - Rank 17",
            "Class Sword Master - Zola - Rank 2",
            "Class Sword Master - Zola - Rank 20",
            "Class Sword Master - Zola - Rank 23",
            "Class Sword Master - Zola - Rank 26",
            "Class Sword Master - Zola - Rank 29",
            "Class Sword Master - Zola - Rank 32",
            "Class Sword Master - Zola - Rank 5",
            "Class Sword Master - Zola - Rank 8",
        ]))
        class_monk_shu.add_locations(get_location_names_with_ids([
            "Class Monk - Shu - Rank 10",
            "Class Monk - Shu - Rank 13",
            "Class Monk - Shu - Rank 16",
            "Class Monk - Shu - Rank 19",
            "Class Monk - Shu - Rank 22",
            "Class Monk - Shu - Rank 25",
            "Class Monk - Shu - Rank 28",
            "Class Monk - Shu - Rank 31",
            "Class Monk - Shu - Rank 4",
            "Class Monk - Shu - Rank 7",
        ]))
        class_monk_jiro.add_locations(get_location_names_with_ids([
            "Class Monk - Jiro - Rank 10",
            "Class Monk - Jiro - Rank 13",
            "Class Monk - Jiro - Rank 16",
            "Class Monk - Jiro - Rank 19",
            "Class Monk - Jiro - Rank 22",
            "Class Monk - Jiro - Rank 25",
            "Class Monk - Jiro - Rank 28",
            "Class Monk - Jiro - Rank 31",
            "Class Monk - Jiro - Rank 4",
            "Class Monk - Jiro - Rank 7",
        ]))
        class_monk_kluke.add_locations(get_location_names_with_ids([
            "Class Monk - Kluke - Rank 10",
            "Class Monk - Kluke - Rank 13",
            "Class Monk - Kluke - Rank 16",
            "Class Monk - Kluke - Rank 19",
            "Class Monk - Kluke - Rank 22",
            "Class Monk - Kluke - Rank 25",
            "Class Monk - Kluke - Rank 28",
            "Class Monk - Kluke - Rank 31",
            "Class Monk - Kluke - Rank 4",
            "Class Monk - Kluke - Rank 7",
        ]))
        class_monk_marumaro.add_locations(get_location_names_with_ids([
            "Class Monk - Marumaro - Rank 10",
            "Class Monk - Marumaro - Rank 13",
            "Class Monk - Marumaro - Rank 16",
            "Class Monk - Marumaro - Rank 19",
            "Class Monk - Marumaro - Rank 22",
            "Class Monk - Marumaro - Rank 25",
            "Class Monk - Marumaro - Rank 28",
            "Class Monk - Marumaro - Rank 31",
            "Class Monk - Marumaro - Rank 4",
            "Class Monk - Marumaro - Rank 7",
        ]))
        class_monk_zola.add_locations(get_location_names_with_ids([
            "Class Monk - Zola - Rank 10",
            "Class Monk - Zola - Rank 13",
            "Class Monk - Zola - Rank 16",
            "Class Monk - Zola - Rank 19",
            "Class Monk - Zola - Rank 22",
            "Class Monk - Zola - Rank 25",
            "Class Monk - Zola - Rank 28",
            "Class Monk - Zola - Rank 31",
            "Class Monk - Zola - Rank 4",
            "Class Monk - Zola - Rank 7",
        ]))
        class_guardian_shu.add_locations(get_location_names_with_ids([
            "Class Guardian - Shu - Rank 12",
            "Class Guardian - Shu - Rank 15",
            "Class Guardian - Shu - Rank 18",
            "Class Guardian - Shu - Rank 21",
            "Class Guardian - Shu - Rank 24",
            "Class Guardian - Shu - Rank 27",
            "Class Guardian - Shu - Rank 3",
            "Class Guardian - Shu - Rank 30",
            "Class Guardian - Shu - Rank 33",
            "Class Guardian - Shu - Rank 6",
            "Class Guardian - Shu - Rank 9",
        ]))
        class_guardian_jiro.add_locations(get_location_names_with_ids([
            "Class Guardian - Jiro - Rank 12",
            "Class Guardian - Jiro - Rank 15",
            "Class Guardian - Jiro - Rank 18",
            "Class Guardian - Jiro - Rank 21",
            "Class Guardian - Jiro - Rank 24",
            "Class Guardian - Jiro - Rank 27",
            "Class Guardian - Jiro - Rank 3",
            "Class Guardian - Jiro - Rank 30",
            "Class Guardian - Jiro - Rank 33",
            "Class Guardian - Jiro - Rank 6",
            "Class Guardian - Jiro - Rank 9",
        ]))
        class_guardian_kluke.add_locations(get_location_names_with_ids([
            "Class Guardian - Kluke - Rank 12",
            "Class Guardian - Kluke - Rank 15",
            "Class Guardian - Kluke - Rank 18",
            "Class Guardian - Kluke - Rank 21",
            "Class Guardian - Kluke - Rank 24",
            "Class Guardian - Kluke - Rank 27",
            "Class Guardian - Kluke - Rank 3",
            "Class Guardian - Kluke - Rank 30",
            "Class Guardian - Kluke - Rank 33",
            "Class Guardian - Kluke - Rank 6",
            "Class Guardian - Kluke - Rank 9",
        ]))
        class_guardian_marumaro.add_locations(get_location_names_with_ids([
            "Class Guardian - Marumaro - Rank 12",
            "Class Guardian - Marumaro - Rank 15",
            "Class Guardian - Marumaro - Rank 18",
            "Class Guardian - Marumaro - Rank 21",
            "Class Guardian - Marumaro - Rank 24",
            "Class Guardian - Marumaro - Rank 27",
            "Class Guardian - Marumaro - Rank 3",
            "Class Guardian - Marumaro - Rank 30",
            "Class Guardian - Marumaro - Rank 33",
            "Class Guardian - Marumaro - Rank 6",
            "Class Guardian - Marumaro - Rank 9",
        ]))
        class_guardian_zola.add_locations(get_location_names_with_ids([
            "Class Guardian - Zola - Rank 12",
            "Class Guardian - Zola - Rank 15",
            "Class Guardian - Zola - Rank 18",
            "Class Guardian - Zola - Rank 21",
            "Class Guardian - Zola - Rank 24",
            "Class Guardian - Zola - Rank 27",
            "Class Guardian - Zola - Rank 3",
            "Class Guardian - Zola - Rank 30",
            "Class Guardian - Zola - Rank 33",
            "Class Guardian - Zola - Rank 6",
            "Class Guardian - Zola - Rank 9",
        ]))
        class_assassin_shu.add_locations(get_location_names_with_ids([
            "Class Assassin - Shu - Rank 11",
            "Class Assassin - Shu - Rank 14",
            "Class Assassin - Shu - Rank 17",
            "Class Assassin - Shu - Rank 2",
            "Class Assassin - Shu - Rank 20",
            "Class Assassin - Shu - Rank 23",
            "Class Assassin - Shu - Rank 26",
            "Class Assassin - Shu - Rank 29",
            "Class Assassin - Shu - Rank 32",
            "Class Assassin - Shu - Rank 35",
            "Class Assassin - Shu - Rank 5",
            "Class Assassin - Shu - Rank 8",
        ]))
        class_assassin_jiro.add_locations(get_location_names_with_ids([
            "Class Assassin - Jiro - Rank 11",
            "Class Assassin - Jiro - Rank 14",
            "Class Assassin - Jiro - Rank 17",
            "Class Assassin - Jiro - Rank 2",
            "Class Assassin - Jiro - Rank 20",
            "Class Assassin - Jiro - Rank 23",
            "Class Assassin - Jiro - Rank 26",
            "Class Assassin - Jiro - Rank 29",
            "Class Assassin - Jiro - Rank 32",
            "Class Assassin - Jiro - Rank 35",
            "Class Assassin - Jiro - Rank 5",
            "Class Assassin - Jiro - Rank 8",
        ]))
        class_assassin_kluke.add_locations(get_location_names_with_ids([
            "Class Assassin - Kluke - Rank 11",
            "Class Assassin - Kluke - Rank 14",
            "Class Assassin - Kluke - Rank 17",
            "Class Assassin - Kluke - Rank 2",
            "Class Assassin - Kluke - Rank 20",
            "Class Assassin - Kluke - Rank 23",
            "Class Assassin - Kluke - Rank 26",
            "Class Assassin - Kluke - Rank 29",
            "Class Assassin - Kluke - Rank 32",
            "Class Assassin - Kluke - Rank 35",
            "Class Assassin - Kluke - Rank 5",
            "Class Assassin - Kluke - Rank 8",
        ]))
        class_assassin_marumaro.add_locations(get_location_names_with_ids([
            "Class Assassin - Marumaro - Rank 11",
            "Class Assassin - Marumaro - Rank 14",
            "Class Assassin - Marumaro - Rank 17",
            "Class Assassin - Marumaro - Rank 2",
            "Class Assassin - Marumaro - Rank 20",
            "Class Assassin - Marumaro - Rank 23",
            "Class Assassin - Marumaro - Rank 26",
            "Class Assassin - Marumaro - Rank 29",
            "Class Assassin - Marumaro - Rank 32",
            "Class Assassin - Marumaro - Rank 35",
            "Class Assassin - Marumaro - Rank 5",
            "Class Assassin - Marumaro - Rank 8",
        ]))
        class_assassin_zola.add_locations(get_location_names_with_ids([
            "Class Assassin - Zola - Rank 11",
            "Class Assassin - Zola - Rank 14",
            "Class Assassin - Zola - Rank 17",
            "Class Assassin - Zola - Rank 2",
            "Class Assassin - Zola - Rank 20",
            "Class Assassin - Zola - Rank 23",
            "Class Assassin - Zola - Rank 26",
            "Class Assassin - Zola - Rank 29",
            "Class Assassin - Zola - Rank 32",
            "Class Assassin - Zola - Rank 35",
            "Class Assassin - Zola - Rank 5",
            "Class Assassin - Zola - Rank 8",
        ]))
        class_generalist_shu.add_locations(get_location_names_with_ids([
            "Class Generalist - Shu - Rank 11",
            "Class Generalist - Shu - Rank 15",
            "Class Generalist - Shu - Rank 18",
            "Class Generalist - Shu - Rank 22",
            "Class Generalist - Shu - Rank 25",
            "Class Generalist - Shu - Rank 29",
            "Class Generalist - Shu - Rank 32",
            "Class Generalist - Shu - Rank 36",
            "Class Generalist - Shu - Rank 4",
            "Class Generalist - Shu - Rank 8",
        ]))
        class_generalist_jiro.add_locations(get_location_names_with_ids([
            "Class Generalist - Jiro - Rank 11",
            "Class Generalist - Jiro - Rank 15",
            "Class Generalist - Jiro - Rank 18",
            "Class Generalist - Jiro - Rank 22",
            "Class Generalist - Jiro - Rank 25",
            "Class Generalist - Jiro - Rank 29",
            "Class Generalist - Jiro - Rank 32",
            "Class Generalist - Jiro - Rank 36",
            "Class Generalist - Jiro - Rank 4",
            "Class Generalist - Jiro - Rank 8",
        ]))
        class_generalist_kluke.add_locations(get_location_names_with_ids([
            "Class Generalist - Kluke - Rank 11",
            "Class Generalist - Kluke - Rank 15",
            "Class Generalist - Kluke - Rank 18",
            "Class Generalist - Kluke - Rank 22",
            "Class Generalist - Kluke - Rank 25",
            "Class Generalist - Kluke - Rank 29",
            "Class Generalist - Kluke - Rank 32",
            "Class Generalist - Kluke - Rank 36",
            "Class Generalist - Kluke - Rank 4",
            "Class Generalist - Kluke - Rank 8",
        ]))
        class_generalist_marumaro.add_locations(get_location_names_with_ids([
            "Class Generalist - Marumaro - Rank 11",
            "Class Generalist - Marumaro - Rank 15",
            "Class Generalist - Marumaro - Rank 18",
            "Class Generalist - Marumaro - Rank 22",
            "Class Generalist - Marumaro - Rank 25",
            "Class Generalist - Marumaro - Rank 29",
            "Class Generalist - Marumaro - Rank 32",
            "Class Generalist - Marumaro - Rank 36",
            "Class Generalist - Marumaro - Rank 4",
            "Class Generalist - Marumaro - Rank 8",
        ]))
        class_generalist_zola.add_locations(get_location_names_with_ids([
            "Class Generalist - Zola - Rank 11",
            "Class Generalist - Zola - Rank 15",
            "Class Generalist - Zola - Rank 18",
            "Class Generalist - Zola - Rank 22",
            "Class Generalist - Zola - Rank 25",
            "Class Generalist - Zola - Rank 29",
            "Class Generalist - Zola - Rank 32",
            "Class Generalist - Zola - Rank 36",
            "Class Generalist - Zola - Rank 4",
            "Class Generalist - Zola - Rank 8",
        ]))
    
def create_events(world: BlueDragonWorld) -> None:
    primitive_cube_cauldron_chamber = world.get_region("Primitive Cube - Cauldron Chamber")
    primitive_cube_cauldron_chamber.add_event("Destroy Defeated", "Victory", location_type=BlueDragonLocation, item_type=items.BlueDragonItem)