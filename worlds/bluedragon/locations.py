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
    "Alumaru Village Chest ID #689" : 1,
    "Alumaru Village Chest ID #690" : 2,
    "Alumaru Village Chest ID #691" : 3,
    "Alumaru Village Chest ID #692" : 4,
    "Alumaru Village Chest ID #693" : 5,
    "Alumaru Village Chest ID #694" : 6,
    # Alumaru Village Inn - 2F
    "Alumaru Village Inn - 2F Chest ID #1084" : 7,
    "Alumaru Village Inn - 2F Chest ID #1085" : 8,
    "Alumaru Village Inn - 2F Chest ID #1086" : 9,
    # Alumaru Village Scholar's House
    "Alumaru Village Scholar's House Chest ID #1083" : 10,
    # Alumaru Village Sura-Sura's Friend's House
    "Alumaru Village Sura-Sura's Friend's House Chest ID #1025" : 11,
    "Alumaru Village Sura-Sura's Friend's House Chest ID #1026" : 12,
    "Alumaru Village Sura-Sura's Friend's House Chest ID #1027" : 13,
    "Alumaru Village Sura-Sura's Friend's House Chest ID #1028" : 14,
    # Ancient Factory
    "Ancient Factory Chest ID #1104" : 15,
    "Ancient Factory Chest ID #288" : 16,
    "Ancient Factory Chest ID #289" : 17,
    "Ancient Factory Chest ID #290" : 18,
    "Ancient Factory Chest ID #291" : 19,
    "Ancient Factory Chest ID #292" : 20,
    "Ancient Factory Chest ID #293" : 21,
    "Ancient Factory Chest ID #294" : 22,
    "Ancient Factory Chest ID #296" : 23,
    "Ancient Factory Chest ID #298" : 24,
    "Ancient Factory Chest ID #299" : 25,
    "Ancient Factory Chest ID #300" : 26,
    "Ancient Factory Chest ID #301" : 27,
    "Ancient Factory Chest ID #302" : 28,
    "Ancient Factory Chest ID #303" : 29,
    "Ancient Factory Chest ID #304" : 30,
    "Ancient Factory Chest ID #305" : 31,
    "Ancient Factory Chest ID #306" : 32,
    "Ancient Factory Chest ID #307" : 33,
    # Ancient Hospital Ruins - 1F
    "Ancient Hospital Ruins - 1F Chest ID #54" : 34,
    "Ancient Hospital Ruins - 1F Chest ID #55" : 35,
    "Ancient Hospital Ruins - 1F Chest ID #56" : 36,
    "Ancient Hospital Ruins - 1F Chest ID #57" : 37,
    "Ancient Hospital Ruins - 1F Chest ID #58" : 38,
    "Ancient Hospital Ruins - 1F Chest ID #59" : 39,
    "Ancient Hospital Ruins - 1F Chest ID #60" : 40,
    "Ancient Hospital Ruins - 1F Chest ID #61" : 41,
    # Ancient Hospital Ruins - 2F
    "Ancient Hospital Ruins - 2F Chest ID #63" : 42,
    "Ancient Hospital Ruins - 2F Chest ID #64" : 43,
    "Ancient Hospital Ruins - 2F Chest ID #65" : 44,
    "Ancient Hospital Ruins - 2F Chest ID #66" : 45,
    "Ancient Hospital Ruins - 2F Chest ID #67" : 46,
    "Ancient Hospital Ruins - 2F Chest ID #68" : 47,
    "Ancient Hospital Ruins - 2F Chest ID #70" : 48,
    "Ancient Hospital Ruins - 2F Chest ID #71" : 49,
    "Ancient Hospital Ruins - 2F Chest ID #72" : 50,
    "Ancient Hospital Ruins - 2F Chest ID #73" : 51,
    # Ancient Hospital Ruins - 3F
    "Ancient Hospital Ruins - 3F Chest ID #78" : 52,
    "Ancient Hospital Ruins - 3F Chest ID #79" : 53,
    "Ancient Hospital Ruins - 3F Chest ID #80" : 54,
    "Ancient Hospital Ruins - 3F Chest ID #81" : 55,
    "Ancient Hospital Ruins - 3F Chest ID #82" : 56,
    "Ancient Hospital Ruins - 3F Chest ID #83" : 57,
    "Ancient Hospital Ruins - 3F Chest ID #84" : 58,
    "Ancient Hospital Ruins - 3F Chest ID #85" : 59,
    "Ancient Hospital Ruins - 3F Chest ID #86" : 60,
    "Ancient Hospital Ruins - 3F Chest ID #87" : 61,
    "Ancient Hospital Ruins - 3F Chest ID #983" : 62,
    # Ancient Hospital Ruins - Entrance
    "Ancient Hospital Ruins - Entrance Chest ID #95" : 63,
    "Ancient Hospital Ruins - Entrance Chest ID #96" : 64,
    # Ancient Hospital Ruins - Hall
    "Ancient Hospital Ruins - Hall Chest ID #88" : 65,
    "Ancient Hospital Ruins - Hall Chest ID #89" : 66,
    "Ancient Hospital Ruins - Hall Chest ID #90" : 67,
    # Ancient Prison - Moat
    "Ancient Prison - Moat Chest ID #314" : 68,
    "Ancient Prison - Moat Chest ID #315" : 69,
    "Ancient Prison - Moat Chest ID #316" : 70,
    "Ancient Prison - Moat Chest ID #317" : 71,
    # Ancient Ruins - Caverns
    "Ancient Ruins - Caverns Chest ID #1" : 72,
    "Ancient Ruins - Caverns Chest ID #1100" : 73,
    "Ancient Ruins - Caverns Chest ID #1101" : 74,
    "Ancient Ruins - Caverns Chest ID #1102" : 75,
    "Ancient Ruins - Caverns Chest ID #2" : 76,
    "Ancient Ruins - Caverns Chest ID #3" : 77,
    "Ancient Ruins - Caverns Chest ID #4" : 78,
    "Ancient Ruins - Caverns Chest ID #5" : 79,
    "Ancient Ruins - Caverns Chest ID #6" : 80,
    "Ancient Ruins - Caverns Chest ID #7" : 81,
    "Ancient Ruins - Caverns Chest ID #9" : 82,
    # Ancient Ruins - Forest
    "Ancient Ruins - Forest Chest ID #377" : 83,
    "Ancient Ruins - Forest Chest ID #378" : 84,
    "Ancient Ruins - Forest Chest ID #379" : 85,
    "Ancient Ruins - Forest Chest ID #380" : 86,
    "Ancient Ruins - Forest Chest ID #381" : 87,
    "Ancient Ruins - Forest Chest ID #382" : 88,
    "Ancient Ruins - Forest Chest ID #383" : 89,
    "Ancient Ruins - Forest Chest ID #384" : 90,
    "Ancient Ruins - Forest Chest ID #385" : 91,
    "Ancient Ruins - Forest Chest ID #386" : 92,
    "Ancient Ruins - Forest Chest ID #387" : 93,
    "Ancient Ruins - Forest Chest ID #388" : 94,
    "Ancient Ruins - Forest Chest ID #390" : 95,
    "Ancient Ruins - Forest Chest ID #391" : 96,
    "Ancient Ruins - Forest Chest ID #392" : 97,
    # Aurora Ruins
    "Aurora Ruins Chest ID #499" : 98,
    # Baroy Town
    "Baroy Town Chest ID #709" : 99,
    # Baroy Town - Gate Room Control Room
    "Baroy Town - Gate Room Control Room Chest ID #710" : 100,
    # Baroy Town - Gate Room Maintenance Room
    "Baroy Town - Gate Room Maintenance Room Chest ID #707" : 101,
    # Baroy Town - Temple Basement
    "Baroy Town - Temple Basement Chest ID #702" : 102,
    "Baroy Town - Temple Basement Chest ID #703" : 103,
    # Baroy Town House Near Temple
    "Baroy Town House Near Temple Chest ID #1032" : 104,
    "Baroy Town House Near Temple Chest ID #1033" : 105,
    "Baroy Town House Near Temple Chest ID #704" : 106,
    # Baroy Town House by General Store
    "Baroy Town House by General Store Chest ID #1034" : 107,
    "Baroy Town House by General Store Chest ID #1035" : 108,
    "Baroy Town House by General Store Chest ID #706" : 109,
    # Baroy Town Inn - 2F
    "Baroy Town Inn - 2F Chest ID #1039" : 110,
    "Baroy Town Inn - 2F Chest ID #1040" : 111,
    "Baroy Town Inn - 2F Chest ID #1041" : 112,
    "Baroy Town Inn - 2F Chest ID #1042" : 113,
    # Baroy Town Rebuilding Garage
    "Baroy Town Rebuilding Garage Chest ID #1036" : 114,
    "Baroy Town Rebuilding Garage Chest ID #1037" : 115,
    "Baroy Town Rebuilding Garage Chest ID #1038" : 116,
    "Baroy Town Rebuilding Garage Chest ID #708" : 117,
    # Baroy Town Waiting Room - 1F
    "Baroy Town Waiting Room - 1F Chest ID #1029" : 118,
    "Baroy Town Waiting Room - 1F Chest ID #1030" : 119,
    "Baroy Town Waiting Room - 1F Chest ID #705" : 120,
    # Baroy Town Waiting Room - 2F
    "Baroy Town Waiting Room - 2F Chest ID #1031" : 121,
    # Devour Forest
    "Devour Forest Chest ID #348" : 122,
    "Devour Forest Chest ID #349" : 123,
    "Devour Forest Chest ID #351" : 124,
    "Devour Forest Chest ID #352" : 125,
    "Devour Forest Chest ID #353" : 126,
    "Devour Forest Chest ID #354" : 127,
    "Devour Forest Chest ID #355" : 128,
    "Devour Forest Chest ID #356" : 129,
    "Devour Forest Chest ID #357" : 130,
    "Devour Forest Chest ID #358" : 131,
    "Devour Forest Chest ID #365" : 132,
    "Devour Forest Chest ID #367" : 133,
    "Devour Forest Chest ID #368" : 134,
    "Devour Forest Chest ID #369" : 135,
    "Devour Forest Chest ID #371" : 136,
    "Devour Forest Chest ID #372" : 137,
    "Devour Forest Chest ID #373" : 138,
    "Devour Forest Chest ID #374" : 139,
    "Devour Forest Chest ID #375" : 140,
    # Devour Village
    "Devour Village Chest ID #731" : 141,
    "Devour Village Chest ID #732" : 142,
    # Devour Village Inn
    "Devour Village Inn Chest ID #1056" : 143,
    "Devour Village Inn Chest ID #1057" : 144,
    # Devour Village Old Lady's House - 1F
    "Devour Village Old Lady's House - 1F Chest ID #1052" : 145,
    "Devour Village Old Lady's House - 1F Chest ID #1053" : 146,
    # Devour Village Old Lady's House - 2F
    "Devour Village Old Lady's House - 2F Chest ID #1054" : 147,
    "Devour Village Old Lady's House - 2F Chest ID #1055" : 148,
    # Devour Village Private House
    "Devour Village Private House Chest ID #1058" : 149,
    "Devour Village Private House Chest ID #1059" : 150,
    "Devour Village Private House Chest ID #1060" : 151,
    "Devour Village Private House Chest ID #1061" : 152,
    # Devour Village Private House - Village Outskirts
    "Devour Village Private House - Village Outskirts Chest ID #1062" : 153,
    "Devour Village Private House - Village Outskirts Chest ID #1063" : 154,
    "Devour Village Private House - Village Outskirts Chest ID #1064" : 155,
    "Devour Village Private House - Village Outskirts Chest ID #733" : 156,
    # Drill Machine - 1F
    "Drill Machine - 1F Chest ID #42" : 157,
    "Drill Machine - 1F Chest ID #43" : 158,
    "Drill Machine - 1F Chest ID #44" : 159,
    "Drill Machine - 1F Chest ID #45" : 160,
    # Drill Machine - 2F
    "Drill Machine - 2F Chest ID #47" : 161,
    "Drill Machine - 2F Chest ID #48" : 162,
    "Drill Machine - 2F Chest ID #49" : 163,
    "Drill Machine - 2F Chest ID #50" : 164,
    "Drill Machine - 2F Chest ID #51" : 165,
    # Eternal Engine Lab
    "Eternal Engine Lab Chest ID #643" : 166,
    # Flying Fortress
    "Flying Fortress Chest ID #10" : 167,
    "Flying Fortress Chest ID #11" : 168,
    "Flying Fortress Chest ID #12" : 169,
    "Flying Fortress Chest ID #13" : 170,
    "Flying Fortress Chest ID #14" : 171,
    # Flying Fortress - 1F
    "Flying Fortress - 1F Chest ID #235" : 172,
    "Flying Fortress - 1F Chest ID #237" : 173,
    "Flying Fortress - 1F Chest ID #240" : 174,
    # Flying Fortress - 2F
    "Flying Fortress - 2F Chest ID #241" : 175,
    "Flying Fortress - 2F Chest ID #242" : 176,
    "Flying Fortress - 2F Chest ID #243" : 177,
    "Flying Fortress - 2F Chest ID #244" : 178,
    "Flying Fortress - 2F Chest ID #245" : 179,
    "Flying Fortress - 2F Chest ID #246" : 180,
    "Flying Fortress - 2F Chest ID #247" : 181,
    "Flying Fortress - 2F Chest ID #248" : 182,
    "Flying Fortress - 2F Chest ID #249" : 183,
    "Flying Fortress - 2F Chest ID #250" : 184,
    "Flying Fortress - 2F Chest ID #251" : 185,
    "Flying Fortress - 2F Chest ID #252" : 186,
    "Flying Fortress - 2F Chest ID #253" : 187,
    "Flying Fortress - 2F Chest ID #256" : 188,
    # Forest of the Dead
    "Forest of the Dead Chest ID #115" : 189,
    "Forest of the Dead Chest ID #118" : 190,
    "Forest of the Dead Chest ID #119" : 191,
    "Forest of the Dead Chest ID #120" : 192,
    "Forest of the Dead Chest ID #121" : 193,
    "Forest of the Dead Chest ID #122" : 194,
    "Forest of the Dead Chest ID #123" : 195,
    "Forest of the Dead Chest ID #124" : 196,
    "Forest of the Dead Chest ID #125" : 197,
    "Forest of the Dead Chest ID #126" : 198,
    "Forest of the Dead Chest ID #127" : 199,
    "Forest of the Dead Chest ID #128" : 200,
    "Forest of the Dead Chest ID #129" : 201,
    "Forest of the Dead Chest ID #130" : 202,
    "Forest of the Dead Chest ID #131" : 203,
    "Forest of the Dead Chest ID #132" : 204,
    "Forest of the Dead Chest ID #134" : 205,
    "Forest of the Dead Chest ID #135" : 206,
    "Forest of the Dead Chest ID #137" : 207,
    "Forest of the Dead Chest ID #138" : 208,
    "Forest of the Dead Chest ID #140" : 209,
    "Forest of the Dead Chest ID #142" : 210,
    "Forest of the Dead Chest ID #144" : 211,
    "Forest of the Dead Chest ID #145" : 212,
    # Gul Mountains
    "Gul Mountains Chest ID #147" : 213,
    "Gul Mountains Chest ID #148" : 214,
    "Gul Mountains Chest ID #149" : 215,
    "Gul Mountains Chest ID #150" : 216,
    "Gul Mountains Chest ID #151" : 217,
    "Gul Mountains Chest ID #152" : 218,
    "Gul Mountains Chest ID #153" : 219,
    "Gul Mountains Chest ID #154" : 220,
    "Gul Mountains Chest ID #155" : 221,
    "Gul Mountains Chest ID #156" : 222,
    "Gul Mountains Chest ID #157" : 223,
    "Gul Mountains Chest ID #158" : 224,
    "Gul Mountains Chest ID #159" : 225,
    "Gul Mountains Chest ID #160" : 226,
    "Gul Mountains Chest ID #163" : 227,
    "Gul Mountains Chest ID #164" : 228,
    "Gul Mountains Chest ID #165" : 229,
    "Gul Mountains Chest ID #166" : 230,
    "Gul Mountains Chest ID #167" : 231,
    "Gul Mountains Chest ID #168" : 232,
    "Gul Mountains Chest ID #169" : 233,
    "Gul Mountains Chest ID #171" : 234,
    "Gul Mountains Chest ID #172" : 235,
    # Head Doctor's Room
    "Head Doctor's Room Chest ID #75" : 236,
    "Head Doctor's Room Chest ID #76" : 237,
    # Jibral Castle - 1F Great Hall
    "Jibral Castle - 1F Great Hall Chest ID #682" : 238,
    # Jibral Castle - 1F Great Hall Kitchen
    "Jibral Castle - 1F Great Hall Kitchen Chest ID #650" : 239,
    # Jibral Castle - 2F Hallway Blademasters' Waiting Quarters
    "Jibral Castle - 2F Hallway Blademasters' Waiting Quarters Chest ID #1007" : 240,
    "Jibral Castle - 2F Hallway Blademasters' Waiting Quarters Chest ID #1008" : 241,
    "Jibral Castle - 2F Hallway Blademasters' Waiting Quarters Chest ID #651" : 242,
    # Jibral Castle - 2F Hallway Minister of State's Hall
    "Jibral Castle - 2F Hallway Minister of State's Hall Chest ID #652" : 243,
    # Jibral Castle - 2F Hallway Senior Minister's Hall
    "Jibral Castle - 2F Hallway Senior Minister's Hall Chest ID #649" : 244,
    # Jibral Castle - 2F Hallway Zola's Quarters
    "Jibral Castle - 2F Hallway Zola's Quarters Chest ID #1009" : 245,
    "Jibral Castle - 2F Hallway Zola's Quarters Chest ID #1010" : 246,
    "Jibral Castle - 2F Hallway Zola's Quarters Chest ID #654" : 247,
    # Jibral Castle - 3F Hallway Guest Quarters
    "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1002" : 248,
    "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1003" : 249,
    "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1004" : 250,
    "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1005" : 251,
    "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1006" : 252,
    # Jibral Castle - 3F Hallway King's Quarters
    "Jibral Castle - 3F Hallway King's Quarters Chest ID #653" : 253,
    # Jibral Castle - Basement Hallway
    "Jibral Castle - Basement Hallway Chest ID #639" : 254,
    "Jibral Castle - Basement Hallway Chest ID #640" : 255,
    "Jibral Castle - Basement Hallway Chest ID #647" : 256,
    "Jibral Castle - Basement Hallway Chest ID #648" : 257,
    # Jibral Castle - Basement Hallway Lounge
    "Jibral Castle - Basement Hallway Lounge Chest ID #646" : 258,
    # Jibral Castle - Basement Hallway Soldiers' Waiting Quarters
    "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #1011" : 259,
    "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #1012" : 260,
    "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #1013" : 261,
    "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #655" : 262,
    "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #656" : 263,
    # Jibral Castle - Inner Courtyard
    "Jibral Castle - Inner Courtyard Chest ID #644" : 264,
    "Jibral Castle - Inner Courtyard Chest ID #645" : 265,
    # Jibral Castle - Inner Courtyard Inn - 1F
    "Jibral Castle - Inner Courtyard Inn - 1F Chest ID #1021" : 266,
    "Jibral Castle - Inner Courtyard Inn - 1F Chest ID #1022" : 267,
    "Jibral Castle - Inner Courtyard Inn - 1F Chest ID #636" : 268,
    # Jibral Castle - Inner Courtyard Inn - 2F
    "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #1023" : 269,
    "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #1024" : 270,
    "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #637" : 271,
    "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #638" : 272,
    # Jibral Castle Town
    "Jibral Castle Town Chest ID #627" : 273,
    "Jibral Castle Town Chest ID #628" : 274,
    # Jibral Castle Town - Bell Tower
    "Jibral Castle Town - Bell Tower Chest ID #626" : 275,
    # Jibral Castle Town - Castle Gate
    "Jibral Castle Town - Castle Gate Chest ID #625" : 276,
    "Jibral Castle Town - Castle Gate Chest ID #629" : 277,
    # Jibral Castle Town Bodyguard's Office
    "Jibral Castle Town Bodyguard's Office Chest ID #1019" : 278,
    "Jibral Castle Town Bodyguard's Office Chest ID #1020" : 279,
    "Jibral Castle Town Bodyguard's Office Chest ID #635" : 280,
    # Jibral Castle Town House by the Fountain
    "Jibral Castle Town House by the Fountain Chest ID #1016" : 281,
    "Jibral Castle Town House by the Fountain Chest ID #1017" : 282,
    "Jibral Castle Town House by the Fountain Chest ID #1018" : 283,
    # Jibral Castle Town Shady Room
    "Jibral Castle Town Shady Room Chest ID #1014" : 284,
    "Jibral Castle Town Shady Room Chest ID #1015" : 285,
    "Jibral Castle Town Shady Room Chest ID #630" : 286,
    "Jibral Castle Town Shady Room Chest ID #631" : 287,
    "Jibral Castle Town Shady Room Chest ID #632" : 288,
    "Jibral Castle Town Shady Room Chest ID #633" : 289,
    "Jibral Castle Town Shady Room Chest ID #634" : 290,
    # Kelaso Village
    "Kelaso Village Chest ID #766" : 291,
    "Kelaso Village Chest ID #767" : 292,
    # Kelaso Village - Underground
    "Kelaso Village - Underground Chest ID #1099" : 293,
    "Kelaso Village - Underground Chest ID #764" : 294,
    "Kelaso Village - Underground Chest ID #765" : 295,
    # Kelaso Village - Underground Feenu's House
    "Kelaso Village - Underground Feenu's House Chest ID #1074" : 296,
    "Kelaso Village - Underground Feenu's House Chest ID #1075" : 297,
    # Kelaso Village - Underground Inn
    "Kelaso Village - Underground Inn Chest ID #1076" : 298,
    "Kelaso Village - Underground Inn Chest ID #1077" : 299,
    "Kelaso Village - Underground Inn Chest ID #1078" : 300,
    "Kelaso Village - Underground Inn Chest ID #1079" : 301,
    "Kelaso Village - Underground Inn Chest ID #1080" : 302,
    # Lago Village
    "Lago Village Chest ID #566" : 303,
    "Lago Village Chest ID #567" : 304,
    "Lago Village Chest ID #568" : 305,
    "Lago Village Chest ID #569" : 306,
    "Lago Village Chest ID #570" : 307,
    "Lago Village Chest ID #579" : 308,
    "Lago Village Chest ID #580" : 309,
    "Lago Village Chest ID #581" : 310,
    # Lago Village Marumaro's House - 1F
    "Lago Village Marumaro's House - 1F Chest ID #990" : 311,
    "Lago Village Marumaro's House - 1F Chest ID #991" : 312,
    # Lago Village Old Man's House
    "Lago Village Old Man's House Chest ID #986" : 313,
    # Lago Village Plant-Lover's House - 1F
    "Lago Village Plant-Lover's House - 1F Chest ID #985" : 314,
    "Lago Village Plant-Lover's House - 1F Chest ID #987" : 315,
    "Lago Village Plant-Lover's House - 1F Chest ID #988" : 316,
    "Lago Village Plant-Lover's House - 1F Chest ID #989" : 317,
    # Lago Village Town Hall
    "Lago Village Town Hall Chest ID #570" : 318,
    "Lago Village Town Hall Chest ID #571" : 319,
    "Lago Village Town Hall Chest ID #984" : 320,
    # Lago Village Village Chief's House - Basement
    "Lago Village Village Chief's House - Basement Chest ID #577" : 321,
    # Laser Field
    "Laser Field Chest ID #257" : 322,
    "Laser Field Chest ID #258" : 323,
    "Laser Field Chest ID #259" : 324,
    "Laser Field Chest ID #260" : 325,
    "Laser Field Chest ID #261" : 326,
    "Laser Field Chest ID #262" : 327,
    "Laser Field Chest ID #263" : 328,
    "Laser Field Chest ID #264" : 329,
    "Laser Field Chest ID #265" : 330,
    "Laser Field Chest ID #266" : 331,
    "Laser Field Chest ID #267" : 332,
    "Laser Field Chest ID #268" : 333,
    "Laser Field Chest ID #269" : 334,
    "Laser Field Chest ID #270" : 335,
    "Laser Field Chest ID #271" : 336,
    "Laser Field Chest ID #272" : 337,
    "Laser Field Chest ID #273" : 338,
    "Laser Field Chest ID #275" : 339,
    "Laser Field Chest ID #276" : 340,
    "Laser Field Chest ID #277" : 341,
    # Lot Wilderness - East
    "Lot Wilderness - East Chest ID #17" : 342,
    "Lot Wilderness - East Chest ID #19" : 343,
    "Lot Wilderness - East Chest ID #20" : 344,
    "Lot Wilderness - East Chest ID #21" : 345,
    "Lot Wilderness - East Chest ID #22" : 346,
    "Lot Wilderness - East Chest ID #23" : 347,
    "Lot Wilderness - East Chest ID #24" : 348,
    "Lot Wilderness - East Chest ID #25" : 349,
    "Lot Wilderness - East Chest ID #26" : 350,
    "Lot Wilderness - East Chest ID #27" : 351,
    "Lot Wilderness - East Chest ID #29" : 352,
    "Lot Wilderness - East Chest ID #30" : 353,
    "Lot Wilderness - East Chest ID #31" : 354,
    # Lot Wilderness - West
    "Lot Wilderness - West Chest ID #32" : 355,
    "Lot Wilderness - West Chest ID #33" : 356,
    "Lot Wilderness - West Chest ID #34" : 357,
    "Lot Wilderness - West Chest ID #35" : 358,
    "Lot Wilderness - West Chest ID #36" : 359,
    "Lot Wilderness - West Chest ID #37" : 360,
    "Lot Wilderness - West Chest ID #39" : 361,
    "Lot Wilderness - West Chest ID #40" : 362,
    "Lot Wilderness - West Chest ID #41" : 363,
    # Mecha Base - 1F
    "Mecha Base - 1F Chest ID #419" : 364,
    "Mecha Base - 1F Chest ID #420" : 365,
    "Mecha Base - 1F Chest ID #421" : 366,
    "Mecha Base - 1F Chest ID #422" : 367,
    "Mecha Base - 1F Chest ID #423" : 368,
    "Mecha Base - 1F Chest ID #424" : 369,
    # Mecha Base - 2F
    "Mecha Base - 2F Chest ID #425" : 370,
    "Mecha Base - 2F Chest ID #426" : 371,
    "Mecha Base - 2F Chest ID #427" : 372,
    "Mecha Base - 2F Chest ID #428" : 373,
    # Mecha Base - 3F
    "Mecha Base - 3F Chest ID #429" : 374,
    "Mecha Base - 3F Chest ID #430" : 375,
    "Mecha Base - 3F Chest ID #431" : 376,
    "Mecha Base - 3F Chest ID #432" : 377,
    "Mecha Base - 3F Chest ID #433" : 378,
    "Mecha Base - 3F Chest ID #434" : 379,
    "Mecha Base - 3F Chest ID #435" : 380,
    "Mecha Base - 3F Chest ID #436" : 381,
    "Mecha Base - 3F Chest ID #437" : 382,
    # Mecha Base - 4F
    "Mecha Base - 4F Chest ID #438" : 383,
    "Mecha Base - 4F Chest ID #439" : 384,
    "Mecha Base - 4F Chest ID #440" : 385,
    "Mecha Base - 4F Chest ID #441" : 386,
    "Mecha Base - 4F Chest ID #442" : 387,
    # Mecha Base - Top Floor
    "Mecha Base - Top Floor Chest ID #444" : 388,
    # Mecha Robo Cube
    "Mecha Robo Cube Chest ID #777" : 389,
    "Mecha Robo Cube Chest ID #778" : 390,
    "Mecha Robo Cube Chest ID #779" : 391,
    "Mecha Robo Cube Chest ID #780" : 392,
    # Mechat Crash Site
    "Mechat Crash Site Chest ID #551" : 393,
    "Mechat Crash Site Chest ID #552" : 394,
    "Mechat Crash Site Chest ID #553" : 395,
    "Mechat Crash Site Chest ID #554" : 396,
    "Mechat Crash Site Chest ID #982" : 397,
    # Mountain Cube
    "Mountain Cube Chest ID #781" : 398,
    # Mural Town
    "Mural Town Chest ID #598" : 399,
    "Mural Town Chest ID #603" : 400,
    "Mural Town Chest ID #604" : 401,
    "Mural Town Chest ID #605" : 402,
    "Mural Town Chest ID #606" : 403,
    "Mural Town Chest ID #607" : 404,
    "Mural Town Chest ID #608" : 405,
    # Mural Valley - East
    "Mural Valley - East Chest ID #200" : 406,
    "Mural Valley - East Chest ID #201" : 407,
    "Mural Valley - East Chest ID #202" : 408,
    "Mural Valley - East Chest ID #203" : 409,
    "Mural Valley - East Chest ID #204" : 410,
    "Mural Valley - East Chest ID #205" : 411,
    "Mural Valley - East Chest ID #206" : 412,
    "Mural Valley - East Chest ID #207" : 413,
    "Mural Valley - East Chest ID #208" : 414,
    "Mural Valley - East Chest ID #209" : 415,
    "Mural Valley - East Chest ID #210" : 416,
    "Mural Valley - East Chest ID #211" : 417,
    "Mural Valley - East Chest ID #212" : 418,
    "Mural Valley - East Chest ID #213" : 419,
    "Mural Valley - East Chest ID #214" : 420,
    "Mural Valley - East Chest ID #215" : 421,
    "Mural Valley - East Chest ID #216" : 422,
    "Mural Valley - East Chest ID #217" : 423,
    "Mural Valley - East Chest ID #218" : 424,
    "Mural Valley - East Chest ID #219" : 425,
    "Mural Valley - East Chest ID #221" : 426,
    "Mural Valley - East Chest ID #227" : 427,
    # Mural Valley - West
    "Mural Valley - West Chest ID #174" : 428,
    "Mural Valley - West Chest ID #175" : 429,
    "Mural Valley - West Chest ID #176" : 430,
    "Mural Valley - West Chest ID #177" : 431,
    "Mural Valley - West Chest ID #178" : 432,
    "Mural Valley - West Chest ID #179" : 433,
    "Mural Valley - West Chest ID #180" : 434,
    "Mural Valley - West Chest ID #181" : 435,
    "Mural Valley - West Chest ID #182" : 436,
    "Mural Valley - West Chest ID #183" : 437,
    "Mural Valley - West Chest ID #184" : 438,
    "Mural Valley - West Chest ID #185" : 439,
    "Mural Valley - West Chest ID #186" : 440,
    "Mural Valley - West Chest ID #187" : 441,
    "Mural Valley - West Chest ID #188" : 442,
    "Mural Valley - West Chest ID #189" : 443,
    "Mural Valley - West Chest ID #190" : 444,
    "Mural Valley - West Chest ID #194" : 445,
    # Nene's Fortress - 1F Hallway
    "Nene's Fortress - 1F Hallway Chest ID #328" : 446,
    "Nene's Fortress - 1F Hallway Chest ID #329" : 447,
    "Nene's Fortress - 1F Hallway Chest ID #330" : 448,
    # Nene's Fortress - 2F Hallway
    "Nene's Fortress - 2F Hallway Chest ID #331" : 449,
    "Nene's Fortress - 2F Hallway Chest ID #332" : 450,
    "Nene's Fortress - 2F Hallway Chest ID #334" : 451,
    # Nene's Fortress - 3F Hallway
    "Nene's Fortress - 3F Hallway Chest ID #335" : 452,
    "Nene's Fortress - 3F Hallway Chest ID #337" : 453,
    # Nene's Fortress - 4F Hallway
    "Nene's Fortress - 4F Hallway Chest ID #338" : 454,
    "Nene's Fortress - 4F Hallway Chest ID #339" : 455,
    # Nene's Fortress - 5F Hallway
    "Nene's Fortress - 5F Hallway Chest ID #340" : 456,
    "Nene's Fortress - 5F Hallway Chest ID #341" : 457,
    "Nene's Fortress - 5F Hallway Chest ID #342" : 458,
    "Nene's Fortress - 5F Hallway Chest ID #343" : 459,
    # Noluta Village
    "Noluta Village Chest ID #748" : 460,
    "Noluta Village Chest ID #749" : 461,
    "Noluta Village Chest ID #751" : 462,
    # Noluta Village Frado's House
    "Noluta Village Frado's House Chest ID #1069" : 463,
    # Noluta Village Inn
    "Noluta Village Inn Chest ID #1070" : 464,
    # Noluta Village Item Shop
    "Noluta Village Item Shop Chest ID #1071" : 465,
    "Noluta Village Item Shop Chest ID #750" : 466,
    # Noluta Village Old Man's House
    "Noluta Village Old Man's House Chest ID #1065" : 467,
    "Noluta Village Old Man's House Chest ID #1066" : 468,
    "Noluta Village Old Man's House Chest ID #1067" : 469,
    "Noluta Village Old Man's House Chest ID #1068" : 470,
    # Noluta Village Spell and Accessory Shop
    "Noluta Village Spell and Accessory Shop Chest ID #1072" : 471,
    "Noluta Village Spell and Accessory Shop Chest ID #1073" : 472,
    # Pachess Town
    "Pachess Town Chest ID #714" : 473,
    "Pachess Town Chest ID #715" : 474,
    "Pachess Town Chest ID #716" : 475,
    "Pachess Town Chest ID #717" : 476,
    "Pachess Town Chest ID #719" : 477,
    "Pachess Town Chest ID #720" : 478,
    "Pachess Town Chest ID #721" : 479,
    "Pachess Town Chest ID #722" : 480,
    "Pachess Town Chest ID #723" : 481,
    "Pachess Town Chest ID #724" : 482,
    # Pachess Town - Underground
    "Pachess Town - Underground Chest ID #1088" : 483,
    "Pachess Town - Underground Chest ID #323" : 484,
    "Pachess Town - Underground Chest ID #324" : 485,
    "Pachess Town - Underground Chest ID #326" : 486,
    # Pachess Town Big Family's House
    "Pachess Town Big Family's House Chest ID #1045" : 487,
    "Pachess Town Big Family's House Chest ID #1046" : 488,
    # Pachess Town Elder's House
    "Pachess Town Elder's House Chest ID #1050" : 489,
    "Pachess Town Elder's House Chest ID #1051" : 490,
    # Pachess Town Inn
    "Pachess Town Inn Chest ID #1047" : 491,
    "Pachess Town Inn Chest ID #1048" : 492,
    "Pachess Town Inn Chest ID #1049" : 493,
    "Pachess Town Inn Chest ID #1082" : 494,
    # Pachess Town Large Family's House
    "Pachess Town Large Family's House Chest ID #1045" : 495,
    "Pachess Town Large Family's House Chest ID #1046" : 496,
    # Pachess Town Mr. Bederay's House
    "Pachess Town Mr. Bederay's House Chest ID #1044" : 497,
    # Pachess Town Pacifist's House
    "Pachess Town Pacifist's House Chest ID #1043" : 498,
    # Primitive Cube
    "Primitive Cube Chest ID #456" : 499,
    # Primitive Cube - Cauldron Chamber
    "Primitive Cube - Cauldron Chamber Chest ID #494" : 500,
    "Primitive Cube - Cauldron Chamber Chest ID #495" : 501,
    "Primitive Cube - Cauldron Chamber Chest ID #496" : 502,
    "Primitive Cube - Cauldron Chamber Chest ID #497" : 503,
    # Primitive Cube - Level 1
    "Primitive Cube - Level 1 Chest ID #457" : 504,
    "Primitive Cube - Level 1 Chest ID #458" : 505,
    "Primitive Cube - Level 1 Chest ID #459" : 506,
    "Primitive Cube - Level 1 Chest ID #460" : 507,
    "Primitive Cube - Level 1 Chest ID #461" : 508,
    "Primitive Cube - Level 1 Chest ID #462" : 509,
    "Primitive Cube - Level 1 Chest ID #463" : 510,
    "Primitive Cube - Level 1 Chest ID #464" : 511,
    "Primitive Cube - Level 1 Chest ID #465" : 512,
    "Primitive Cube - Level 1 Chest ID #466" : 513,
    "Primitive Cube - Level 1 Chest ID #467" : 514,
    "Primitive Cube - Level 1 Chest ID #468" : 515,
    "Primitive Cube - Level 1 Chest ID #469" : 516,
    "Primitive Cube - Level 1 Chest ID #470" : 517,
    "Primitive Cube - Level 1 Chest ID #471" : 518,
    "Primitive Cube - Level 1 Chest ID #472" : 519,
    "Primitive Cube - Level 1 Chest ID #473" : 520,
    "Primitive Cube - Level 1 Chest ID #474" : 521,
    "Primitive Cube - Level 1 Chest ID #475" : 522,
    "Primitive Cube - Level 1 Chest ID #476" : 523,
    "Primitive Cube - Level 1 Chest ID #477" : 524,
    "Primitive Cube - Level 1 Chest ID #478" : 525,
    "Primitive Cube - Level 1 Chest ID #479" : 526,
    "Primitive Cube - Level 1 Chest ID #480" : 527,
    "Primitive Cube - Level 1 Chest ID #481" : 528,
    "Primitive Cube - Level 1 Chest ID #482" : 529,
    "Primitive Cube - Level 1 Chest ID #483" : 530,
    "Primitive Cube - Level 1 Chest ID #491" : 531,
    "Primitive Cube - Level 1 Chest ID #492" : 532,
    "Primitive Cube - Level 1 Chest ID #493" : 533,
    # Primitive Cube - Level 2
    "Primitive Cube - Level 2 Chest ID #484" : 534,
    "Primitive Cube - Level 2 Chest ID #485" : 535,
    "Primitive Cube - Level 2 Chest ID #486" : 536,
    "Primitive Cube - Level 2 Chest ID #487" : 537,
    "Primitive Cube - Level 2 Chest ID #488" : 538,
    "Primitive Cube - Level 2 Chest ID #489" : 539,
    "Primitive Cube - Level 2 Chest ID #490" : 540,
    "Primitive Cube - Level 2 Chest ID #535" : 541,
    "Primitive Cube - Level 2 Chest ID #536" : 542,
    # Road to Jibral
    "Road to Jibral Chest ID #233" : 543,
    "Road to Jibral Chest ID #234" : 544,
    # Sea Cube - Deepest Area
    "Sea Cube - Deepest Area Chest ID #408" : 545,
    "Sea Cube - Deepest Area Chest ID #409" : 546,
    "Sea Cube - Deepest Area Chest ID #411" : 547,
    "Sea Cube - Deepest Area Chest ID #412" : 548,
    "Sea Cube - Deepest Area Chest ID #413" : 549,
    "Sea Cube - Deepest Area Chest ID #414" : 550,
    # Sea Cube - Hall
    "Sea Cube - Hall Chest ID #417" : 551,
    "Sea Cube - Hall Chest ID #418" : 552,
    # Sea Cube - Level 1
    "Sea Cube - Level 1 Chest ID #393" : 553,
    "Sea Cube - Level 1 Chest ID #394" : 554,
    "Sea Cube - Level 1 Chest ID #395" : 555,
    # Sea Cube - Level 2
    "Sea Cube - Level 2 Chest ID #396" : 556,
    "Sea Cube - Level 2 Chest ID #397" : 557,
    "Sea Cube - Level 2 Chest ID #398" : 558,
    "Sea Cube - Level 2 Chest ID #399" : 559,
    "Sea Cube - Level 2 Chest ID #400" : 560,
    # Sea Cube - Level 3
    "Sea Cube - Level 3 Chest ID #404" : 561,
    "Sea Cube - Level 3 Chest ID #405" : 562,
    "Sea Cube - Level 3 Chest ID #406" : 563,
    "Sea Cube - Level 3 Chest ID #407" : 564,
    # Sheep Tribe Camp - Forest
    "Sheep Tribe Camp - Forest Chest ID #572" : 565,
    "Sheep Tribe Camp - Forest Chest ID #573" : 566,
    "Sheep Tribe Camp - Forest Chest ID #574" : 567,
    "Sheep Tribe Camp - Forest Chest ID #575" : 568,
    # Sheep Tribe Camp - Lal Mountains
    "Sheep Tribe Camp - Lal Mountains Chest ID #755" : 569,
    "Sheep Tribe Camp - Lal Mountains Chest ID #756" : 570,
    "Sheep Tribe Camp - Lal Mountains Chest ID #757" : 571,
    "Sheep Tribe Camp - Lal Mountains Chest ID #758" : 572,
    "Sheep Tribe Camp - Lal Mountains Chest ID #759" : 573,
    "Sheep Tribe Camp - Lal Mountains Chest ID #760" : 574,
    # Sheep Tribe Camp - Wilderness
    "Sheep Tribe Camp - Wilderness Chest ID #559" : 575,
    "Sheep Tribe Camp - Wilderness Chest ID #560" : 576,
    "Sheep Tribe Camp - Wilderness Chest ID #561" : 577,
    "Sheep Tribe Camp - Wilderness Chest ID #562" : 578,
    "Sheep Tribe Camp - Wilderness Chest ID #563" : 579,
    # Talta Village
    "Talta Village Chest ID #585" : 580,
    "Talta Village Chest ID #586" : 581,
    "Talta Village Chest ID #591" : 582,
    "Talta Village Chest ID #592" : 583,
    "Talta Village Chest ID #593" : 584,
    "Talta Village Chest ID #594" : 585,
    "Talta Village Chest ID #595" : 586,
    "Talta Village Chest ID #596" : 587,
    # Talta Village Camp
    "Talta Village Camp Chest ID #609" : 588,
    "Talta Village Camp Chest ID #611" : 589,
    "Talta Village Camp Chest ID #612" : 590,
    "Talta Village Camp Chest ID #613" : 591,
    # Talta Village Fushira's Workshop
    "Talta Village Fushira's Workshop Chest ID #597" : 592,
    # Talta Village Inn
    "Talta Village Inn Chest ID #1000" : 593,
    "Talta Village Inn Chest ID #585" : 594,
    "Talta Village Inn Chest ID #998" : 595,
    "Talta Village Inn Chest ID #999" : 596,
    # Talta Village Item Shop
    "Talta Village Item Shop Chest ID #1000" : 597,
    "Talta Village Item Shop Chest ID #585" : 598,
    "Talta Village Item Shop Chest ID #998" : 599,
    "Talta Village Item Shop Chest ID #999" : 600,
    # Talta Village Jiro's House - 1F
    "Talta Village Jiro's House - 1F Chest ID #587" : 601,
    "Talta Village Jiro's House - 1F Chest ID #995" : 602,
    # Talta Village Jiro's House - 2F
    "Talta Village Jiro's House - 2F Chest ID #996" : 603,
    # Talta Village Kluke's House - 1F
    "Talta Village Kluke's House - 1F Chest ID #589" : 604,
    # Talta Village Private House
    "Talta Village Private House Chest ID #992" : 605,
    # Talta Village Shu's House
    "Talta Village Shu's House Chest ID #993" : 606,
    "Talta Village Shu's House Chest ID #994" : 607,
    # Treasure Storehouse
    "Treasure Storehouse Chest ID #525" : 608,
    "Treasure Storehouse Chest ID #526" : 609,
    "Treasure Storehouse Chest ID #527" : 610,
    "Treasure Storehouse Chest ID #528" : 611,
    "Treasure Storehouse Chest ID #529" : 612,
    "Treasure Storehouse Chest ID #530" : 613,
    "Treasure Storehouse Chest ID #531" : 614,
    # Treasure Storehouse - 1B
    "Treasure Storehouse - 1B Chest ID #503" : 615,
    "Treasure Storehouse - 1B Chest ID #504" : 616,
    "Treasure Storehouse - 1B Chest ID #505" : 617,
    "Treasure Storehouse - 1B Chest ID #506" : 618,
    "Treasure Storehouse - 1B Chest ID #507" : 619,
    # Treasure Storehouse - 2B
    "Treasure Storehouse - 2B Chest ID #520" : 620,
    "Treasure Storehouse - 2B Chest ID #521" : 621,
    "Treasure Storehouse - 2B Chest ID #522" : 622,
    "Treasure Storehouse - 2B Chest ID #523" : 623,
    # Underground River
    "Underground River Chest ID #278" : 624,
    "Underground River Chest ID #279" : 625,
    "Underground River Chest ID #280" : 626,
    "Underground River Chest ID #281" : 627,
    "Underground River Chest ID #282" : 628,
    "Underground River Chest ID #283" : 629,
    "Underground River Chest ID #284" : 630,
    "Underground River Chest ID #285" : 631,
    "Underground River Chest ID #286" : 632,
    "Underground River Chest ID #287" : 633,
    # Undersea Caverns
    "Undersea Caverns Chest ID #104" : 634,
    "Undersea Caverns Chest ID #105" : 635,
    "Undersea Caverns Chest ID #107" : 636,
    "Undersea Caverns Chest ID #108" : 637,
    "Undersea Caverns Chest ID #109" : 638,
    "Undersea Caverns Chest ID #110" : 639,
    "Undersea Caverns Chest ID #111" : 640,
    "Undersea Caverns Chest ID #112" : 641,
    "Undersea Caverns Chest ID #113" : 642,
    "Undersea Caverns Chest ID #114" : 643,
    "Undersea Caverns Chest ID #534" : 644,
    "Undersea Caverns Chest ID #97" : 645,
    # Upper Mecha Base - 1F
    "Upper Mecha Base - 1F Chest ID #445" : 646,
    "Upper Mecha Base - 1F Chest ID #446" : 647,
    # Upper Mecha Base - 2F
    "Upper Mecha Base - 2F Chest ID #447" : 648,
    "Upper Mecha Base - 2F Chest ID #448" : 649,
    "Upper Mecha Base - 2F Chest ID #449" : 650,
    # Upper Mecha Base - 3F
    "Upper Mecha Base - 3F Chest ID #450" : 651,
    "Upper Mecha Base - 3F Chest ID #451" : 652,
    "Upper Mecha Base - 3F Chest ID #452" : 653,
    # Upper Mecha Base - 4F
    "Upper Mecha Base - 4F Chest ID #453" : 654,
    "Upper Mecha Base - 4F Chest ID #454" : 655,
    # Upper Mecha Base - Top Floor
    "Upper Mecha Base - Top Floor Chest ID #455" : 656,
    # Wire Highlands
    "Wire Highlands Chest ID #309" : 657,
    "Wire Highlands Chest ID #310" : 658,
    "Wire Highlands Chest ID #311" : 659,
    "Wire Highlands Chest ID #312" : 660,
    "Wire Highlands Chest ID #313" : 661,
    # World - Canyon - East
    "World Map - World - Canyon - East Chest ID #906" : 662,
    "World Map - World - Canyon - East Chest ID #907" : 663,
    "World Map - World - Canyon - East Chest ID #908" : 664,
    "World Map - World - Canyon - East Chest ID #909" : 665,
    "World Map - World - Canyon - East Chest ID #910" : 666,
    "World Map - World - Canyon - East Chest ID #911" : 667,
    "World Map - World - Canyon - East Chest ID #912" : 668,
    "World Map - World - Canyon - East Chest ID #913" : 669,
    # World - Canyon - West
    "World Map - World - Canyon - West Chest ID #920" : 670,
    "World Map - World - Canyon - West Chest ID #942" : 671,
    "World Map - World - Canyon - West Chest ID #943" : 672,
    # World - Coastal Road
    "World Map - World - Coastal Road Chest ID #879" : 673,
    "World Map - World - Coastal Road Chest ID #881" : 674,
    # World - Eastern Deserted Island
    "World Map - World - Eastern Deserted Island Chest ID #973" : 675,
    "World Map - World - Eastern Deserted Island Chest ID #974" : 676,
    # World - Eastern Jibral Plains
    "World Map - World - Eastern Jibral Plains Chest ID #887" : 677,
    "World Map - World - Eastern Jibral Plains Chest ID #888" : 678,
    "World Map - World - Eastern Jibral Plains Chest ID #890" : 679,
    # World - Eastern Lot Wilderness
    "World Map - World - Eastern Lot Wilderness Chest ID #853" : 680,
    "World Map - World - Eastern Lot Wilderness Chest ID #854" : 681,
    "World Map - World - Eastern Lot Wilderness Chest ID #855" : 682,
    "World Map - World - Eastern Lot Wilderness Chest ID #856" : 683,
    # World - Exile Forest - North
    "World Map - World - Exile Forest - North Chest ID #893" : 684,
    "World Map - World - Exile Forest - North Chest ID #894" : 685,
    # World - Giant Snow Fields
    "World Map - World - Giant Snow Fields Chest ID #945" : 686,
    "World Map - World - Giant Snow Fields Chest ID #946" : 687,
    "World Map - World - Giant Snow Fields Chest ID #947" : 688,
    "World Map - World - Giant Snow Fields Chest ID #948" : 689,
    "World Map - World - Giant Snow Fields Chest ID #949" : 690,
    "World Map - World - Giant Snow Fields Chest ID #950" : 691,
    "World Map - World - Giant Snow Fields Chest ID #951" : 692,
    "World Map - World - Giant Snow Fields Chest ID #952" : 693,
    # World - Great Desert
    "World Map - World - Great Desert Chest ID #965" : 694,
    "World Map - World - Great Desert Chest ID #966" : 695,
    "World Map - World - Great Desert Chest ID #967" : 696,
    "World Map - World - Great Desert Chest ID #968" : 697,
    "World Map - World - Great Desert Chest ID #969" : 698,
    "World Map - World - Great Desert Chest ID #970" : 699,
    "World Map - World - Great Desert Chest ID #971" : 700,
    "World Map - World - Great Desert Chest ID #972" : 701,
    # World - Gul Highlands
    "World Map - World - Gul Highlands Chest ID #870" : 702,
    "World Map - World - Gul Highlands Chest ID #871" : 703,
    "World Map - World - Gul Highlands Chest ID #872" : 704,
    "World Map - World - Gul Highlands Chest ID #873" : 705,
    "World Map - World - Gul Highlands Chest ID #874" : 706,
    "World Map - World - Gul Highlands Chest ID #875" : 707,
    # World - Gul Mountains
    "World Map - World - Gul Mountains Chest ID #876" : 708,
    "World Map - World - Gul Mountains Chest ID #877" : 709,
    # World - Island of the Dead
    "World Map - World - Island of the Dead Chest ID #869" : 710,
    # World - Jibral Highlands
    "World Map - World - Jibral Highlands Chest ID #898" : 711,
    "World Map - World - Jibral Highlands Chest ID #899" : 712,
    "World Map - World - Jibral Highlands Chest ID #900" : 713,
    "World Map - World - Jibral Highlands Chest ID #901" : 714,
    "World Map - World - Jibral Highlands Chest ID #902" : 715,
    # World - Lago Village - South
    "World Map - World - Lago Village - South Chest ID #863" : 716,
    # World - Lal Highlands
    "World Map - World - Lal Highlands Chest ID #960" : 717,
    # World - Near Alumaru Village
    "World Map - World - Near Alumaru Village Chest ID #897" : 718,
    # World - Near Devour Village
    "World Map - World - Near Devour Village Chest ID #944" : 719,
    # World - Near Exile Forest
    "World Map - World - Near Exile Forest Chest ID #891" : 720,
    "World Map - World - Near Exile Forest Chest ID #892" : 721,
    "World Map - World - Near Exile Forest Chest ID #895" : 722,
    "World Map - World - Near Exile Forest Chest ID #896" : 723,
    # World - Near Jibral Castle
    "World Map - World - Near Jibral Castle Chest ID #889" : 724,
    # World - Near Kelaso Village
    "World Map - World - Near Kelaso Village Chest ID #979" : 725,
    "World Map - World - Near Kelaso Village Chest ID #980" : 726,
    "World Map - World - Near Kelaso Village Chest ID #981" : 727,
    # World - Near Mechat Crash Site
    "World Map - World - Near Mechat Crash Site Chest ID #850" : 728,
    "World Map - World - Near Mechat Crash Site Chest ID #851" : 729,
    "World Map - World - Near Mechat Crash Site Chest ID #852" : 730,
    # World - Near Pachess Town
    "World Map - World - Near Pachess Town Chest ID #915" : 731,
    "World Map - World - Near Pachess Town Chest ID #916" : 732,
    # World - Near Slender Rock
    "World Map - World - Near Slender Rock Chest ID #919" : 733,
    # World - Near Talta Village
    "World Map - World - Near Talta Village Chest ID #878" : 734,
    "World Map - World - Near Talta Village Chest ID #880" : 735,
    # World - Noluta Village - West
    "World Map - World - Noluta Village - West Chest ID #953" : 736,
    "World Map - World - Noluta Village - West Chest ID #954" : 737,
    "World Map - World - Noluta Village - West Chest ID #955" : 738,
    "World Map - World - Noluta Village - West Chest ID #956" : 739,
    "World Map - World - Noluta Village - West Chest ID #957" : 740,
    # World - Northern Giant Ice Fields
    "World Map - World - Northern Giant Ice Fields Chest ID #921" : 741,
    "World Map - World - Northern Giant Ice Fields Chest ID #922" : 742,
    "World Map - World - Northern Giant Ice Fields Chest ID #923" : 743,
    "World Map - World - Northern Giant Ice Fields Chest ID #924" : 744,
    "World Map - World - Northern Giant Ice Fields Chest ID #925" : 745,
    "World Map - World - Northern Giant Ice Fields Chest ID #926" : 746,
    "World Map - World - Northern Giant Ice Fields Chest ID #927" : 747,
    "World Map - World - Northern Giant Ice Fields Chest ID #928" : 748,
    "World Map - World - Northern Giant Ice Fields Chest ID #929" : 749,
    # World - Northern Jibral Plains
    "World Map - World - Northern Jibral Plains Chest ID #882" : 750,
    # World - Northern Lal Mountains
    "World Map - World - Northern Lal Mountains Chest ID #958" : 751,
    "World Map - World - Northern Lal Mountains Chest ID #959" : 752,
    # World - Pachess Plateau
    "World Map - World - Pachess Plateau Chest ID #914" : 753,
    "World Map - World - Pachess Plateau Chest ID #917" : 754,
    "World Map - World - Pachess Plateau Chest ID #918" : 755,
    # World - Southern Deserted Island
    "World Map - World - Southern Deserted Island Chest ID #976" : 756,
    # World - Southern Giant Ice Fields
    "World Map - World - Southern Giant Ice Fields Chest ID #930" : 757,
    "World Map - World - Southern Giant Ice Fields Chest ID #931" : 758,
    "World Map - World - Southern Giant Ice Fields Chest ID #932" : 759,
    "World Map - World - Southern Giant Ice Fields Chest ID #933" : 760,
    "World Map - World - Southern Giant Ice Fields Chest ID #934" : 761,
    "World Map - World - Southern Giant Ice Fields Chest ID #935" : 762,
    "World Map - World - Southern Giant Ice Fields Chest ID #936" : 763,
    "World Map - World - Southern Giant Ice Fields Chest ID #937" : 764,
    "World Map - World - Southern Giant Ice Fields Chest ID #938" : 765,
    "World Map - World - Southern Giant Ice Fields Chest ID #939" : 766,
    "World Map - World - Southern Giant Ice Fields Chest ID #940" : 767,
    "World Map - World - Southern Giant Ice Fields Chest ID #941" : 768,
    # World - Southern Lal Mountains
    "World Map - World - Southern Lal Mountains Chest ID #961" : 769,
    "World Map - World - Southern Lal Mountains Chest ID #962" : 770,
    "World Map - World - Southern Lal Mountains Chest ID #963" : 771,
    "World Map - World - Southern Lal Mountains Chest ID #964" : 772,
    # World - Southwestern Deserted Island
    "World Map - World - Southwestern Deserted Island Chest ID #975" : 773,
    # World - Western Deserted Island
    "World Map - World - Western Deserted Island Chest ID #977" : 774,
    "World Map - World - Western Deserted Island Chest ID #978" : 775,
    # World - Western Jibral Plains
    "World Map - World - Western Jibral Plains Chest ID #883" : 776,
    "World Map - World - Western Jibral Plains Chest ID #884" : 777,
    "World Map - World - Western Jibral Plains Chest ID #885" : 778,
    "World Map - World - Western Jibral Plains Chest ID #886" : 779,
    # World - Western Lot Wilderness
    "World Map - World - Western Lot Wilderness Chest ID #857" : 780,
    "World Map - World - Western Lot Wilderness Chest ID #858" : 781,
    "World Map - World - Western Lot Wilderness Chest ID #859" : 782,
    "World Map - World - Western Lot Wilderness Chest ID #860" : 783,
    "World Map - World - Western Lot Wilderness Chest ID #861" : 784,
    "World Map - World - Western Lot Wilderness Chest ID #862" : 785,
    # World - Wetlands
    "World Map - World - Wetlands Chest ID #864" : 786,
    "World Map - World - Wetlands Chest ID #865" : 787,
    "World Map - World - Wetlands Chest ID #866" : 788,
    "World Map - World - Wetlands Chest ID #867" : 789,
    "World Map - World - Wetlands Chest ID #868" : 790,
    # World - Wire Highlands
    "World Map - World - Wire Highlands Chest ID #903" : 791,
    "World Map - World - Wire Highlands Chest ID #904" : 792,
    "World Map - World - Wire Highlands Chest ID #905" : 793,
    # dg2503
    "dg2503 Chest ID #401" : 794,
    "dg2503 Chest ID #402" : 795,
    "dg2503 Chest ID #403" : 796,

    ##############
    # warpsanity #
    ##############

    # Warp Points
    "Activate Warp Device - Alumaru Village" : 797,
    "Activate Warp Device - Ancient Factory" : 798,
    "Activate Warp Device - Ancient Hospital Ruins" : 799,
    "Activate Warp Device - Ancient Prison - Moat" : 800,
    "Activate Warp Device - Baroy Town" : 801,
    "Activate Warp Device - Devour Village" : 802,
    "Activate Warp Device - Drill Machine" : 803,
    "Activate Warp Device - Forest Camp" : 804,
    "Activate Warp Device - Forest of the Dead" : 805,
    "Activate Warp Device - Gul Mountains" : 806,
    "Activate Warp Device - Jibral Castle Town" : 807,
    "Activate Warp Device - Kelaso Village" : 808,
    "Activate Warp Device - Lago Village" : 809,
    "Activate Warp Device - Lal Mountains Camp" : 810,
    "Activate Warp Device - Laser Field" : 811,
    "Activate Warp Device - Mecha-Robo Cube" : 812,
    "Activate Warp Device - Mural Town" : 813,
    "Activate Warp Device - Noluta Village" : 814,
    "Activate Warp Device - Pachess Town" : 815,
    "Activate Warp Device - Primitive Cube" : 816,
    "Activate Warp Device - Primitive Cube - Cauldron Chamber" : 817,
    "Activate Warp Device - Sea Cube" : 818,
    "Activate Warp Device - Talta Village" : 819,
    # Warp Points
    "Defeat Winking Patroller Boss Reward 1" : 820,
    "Defeat Winking Patroller Boss Reward 10" : 821,
    "Defeat Winking Patroller Boss Reward 11" : 822,
    "Defeat Winking Patroller Boss Reward 12" : 823,
    "Defeat Winking Patroller Boss Reward 13" : 824,
    "Defeat Winking Patroller Boss Reward 14" : 825,
    "Defeat Winking Patroller Boss Reward 15" : 826,
    "Defeat Winking Patroller Boss Reward 16" : 827,
    "Defeat Winking Patroller Boss Reward 17" : 828,
    "Defeat Winking Patroller Boss Reward 18" : 829,
    "Defeat Winking Patroller Boss Reward 19" : 830,
    "Defeat Winking Patroller Boss Reward 2" : 831,
    "Defeat Winking Patroller Boss Reward 20" : 832,
    "Defeat Winking Patroller Boss Reward 21" : 833,
    "Defeat Winking Patroller Boss Reward 22" : 834,
    "Defeat Winking Patroller Boss Reward 23" : 835,
    "Defeat Winking Patroller Boss Reward 3" : 836,
    "Defeat Winking Patroller Boss Reward 4" : 837,
    "Defeat Winking Patroller Boss Reward 5" : 838,
    "Defeat Winking Patroller Boss Reward 6" : 839,
    "Defeat Winking Patroller Boss Reward 7" : 840,
    "Defeat Winking Patroller Boss Reward 8" : 841,
    "Defeat Winking Patroller Boss Reward 9" : 842,

    ###############
    # skillsanity #
    ###############

    # Class Assassin
    "Class Assassin - Rank 11" : 843,
    "Class Assassin - Rank 14" : 844,
    "Class Assassin - Rank 17" : 845,
    "Class Assassin - Rank 2" : 846,
    "Class Assassin - Rank 20" : 847,
    "Class Assassin - Rank 23" : 848,
    "Class Assassin - Rank 26" : 849,
    "Class Assassin - Rank 29" : 850,
    "Class Assassin - Rank 32" : 851,
    "Class Assassin - Rank 35" : 852,
    "Class Assassin - Rank 5" : 853,
    "Class Assassin - Rank 8" : 854,
    # Class Barrier Magic
    "Class Barrier Magic - Rank 12" : 855,
    "Class Barrier Magic - Rank 15" : 856,
    "Class Barrier Magic - Rank 18" : 857,
    "Class Barrier Magic - Rank 21" : 858,
    "Class Barrier Magic - Rank 24" : 859,
    "Class Barrier Magic - Rank 27" : 860,
    "Class Barrier Magic - Rank 3" : 861,
    "Class Barrier Magic - Rank 30" : 862,
    "Class Barrier Magic - Rank 50" : 863,
    "Class Barrier Magic - Rank 6" : 864,
    "Class Barrier Magic - Rank 9" : 865,
    # Class Black Magic
    "Class Black Magic - Rank 12" : 866,
    "Class Black Magic - Rank 16" : 867,
    "Class Black Magic - Rank 20" : 868,
    "Class Black Magic - Rank 24" : 869,
    "Class Black Magic - Rank 28" : 870,
    "Class Black Magic - Rank 32" : 871,
    "Class Black Magic - Rank 36" : 872,
    "Class Black Magic - Rank 4" : 873,
    "Class Black Magic - Rank 8" : 874,
    # Class Generalist
    "Class Generalist - Rank 11" : 875,
    "Class Generalist - Rank 15" : 876,
    "Class Generalist - Rank 18" : 877,
    "Class Generalist - Rank 22" : 878,
    "Class Generalist - Rank 25" : 879,
    "Class Generalist - Rank 29" : 880,
    "Class Generalist - Rank 32" : 881,
    "Class Generalist - Rank 36" : 882,
    "Class Generalist - Rank 4" : 883,
    "Class Generalist - Rank 8" : 884,
    # Class Guardian
    "Class Guardian - Rank 12" : 885,
    "Class Guardian - Rank 15" : 886,
    "Class Guardian - Rank 18" : 887,
    "Class Guardian - Rank 21" : 888,
    "Class Guardian - Rank 24" : 889,
    "Class Guardian - Rank 27" : 890,
    "Class Guardian - Rank 3" : 891,
    "Class Guardian - Rank 30" : 892,
    "Class Guardian - Rank 33" : 893,
    "Class Guardian - Rank 6" : 894,
    "Class Guardian - Rank 9" : 895,
    # Class Monk
    "Class Monk - Rank 10" : 896,
    "Class Monk - Rank 13" : 897,
    "Class Monk - Rank 16" : 898,
    "Class Monk - Rank 19" : 899,
    "Class Monk - Rank 22" : 900,
    "Class Monk - Rank 25" : 901,
    "Class Monk - Rank 28" : 902,
    "Class Monk - Rank 31" : 903,
    "Class Monk - Rank 4" : 904,
    "Class Monk - Rank 7" : 905,
    # Class Support Magic
    "Class Support Magic - Rank 11" : 906,
    "Class Support Magic - Rank 15" : 907,
    "Class Support Magic - Rank 19" : 908,
    "Class Support Magic - Rank 23" : 909,
    "Class Support Magic - Rank 27" : 910,
    "Class Support Magic - Rank 3" : 911,
    "Class Support Magic - Rank 31" : 912,
    "Class Support Magic - Rank 35" : 913,
    "Class Support Magic - Rank 7" : 914,
    # Class Sword Master
    "Class Sword Master - Rank 11" : 915,
    "Class Sword Master - Rank 14" : 916,
    "Class Sword Master - Rank 17" : 917,
    "Class Sword Master - Rank 2" : 918,
    "Class Sword Master - Rank 20" : 919,
    "Class Sword Master - Rank 23" : 920,
    "Class Sword Master - Rank 26" : 921,
    "Class Sword Master - Rank 29" : 922,
    "Class Sword Master - Rank 32" : 923,
    "Class Sword Master - Rank 5" : 924,
    "Class Sword Master - Rank 8" : 925,
    # Class White Magic
    "Class White Magic - Rank 12" : 926,
    "Class White Magic - Rank 15" : 927,
    "Class White Magic - Rank 18" : 928,
    "Class White Magic - Rank 21" : 929,
    "Class White Magic - Rank 24" : 930,
    "Class White Magic - Rank 27" : 931,
    "Class White Magic - Rank 3" : 932,
    "Class White Magic - Rank 30" : 933,
    "Class White Magic - Rank 33" : 934,
    "Class White Magic - Rank 6" : 935,
    "Class White Magic - Rank 9" : 936,
    # Class Assassin - Jiro
    "Class Assassin - Jiro - Rank 11" : 937,
    "Class Assassin - Jiro - Rank 14" : 938,
    "Class Assassin - Jiro - Rank 17" : 939,
    "Class Assassin - Jiro - Rank 2" : 940,
    "Class Assassin - Jiro - Rank 20" : 941,
    "Class Assassin - Jiro - Rank 23" : 942,
    "Class Assassin - Jiro - Rank 26" : 943,
    "Class Assassin - Jiro - Rank 29" : 944,
    "Class Assassin - Jiro - Rank 32" : 945,
    "Class Assassin - Jiro - Rank 35" : 946,
    "Class Assassin - Jiro - Rank 5" : 947,
    "Class Assassin - Jiro - Rank 8" : 948,
    # Class Assassin - Kluke
    "Class Assassin - Kluke - Rank 11" : 949,
    "Class Assassin - Kluke - Rank 14" : 950,
    "Class Assassin - Kluke - Rank 17" : 951,
    "Class Assassin - Kluke - Rank 2" : 952,
    "Class Assassin - Kluke - Rank 20" : 953,
    "Class Assassin - Kluke - Rank 23" : 954,
    "Class Assassin - Kluke - Rank 26" : 955,
    "Class Assassin - Kluke - Rank 29" : 956,
    "Class Assassin - Kluke - Rank 32" : 957,
    "Class Assassin - Kluke - Rank 35" : 958,
    "Class Assassin - Kluke - Rank 5" : 959,
    "Class Assassin - Kluke - Rank 8" : 960,
    # Class Assassin - Marumaro
    "Class Assassin - Marumaro - Rank 11" : 961,
    "Class Assassin - Marumaro - Rank 14" : 962,
    "Class Assassin - Marumaro - Rank 17" : 963,
    "Class Assassin - Marumaro - Rank 2" : 964,
    "Class Assassin - Marumaro - Rank 20" : 965,
    "Class Assassin - Marumaro - Rank 23" : 966,
    "Class Assassin - Marumaro - Rank 26" : 967,
    "Class Assassin - Marumaro - Rank 29" : 968,
    "Class Assassin - Marumaro - Rank 32" : 969,
    "Class Assassin - Marumaro - Rank 35" : 970,
    "Class Assassin - Marumaro - Rank 5" : 971,
    "Class Assassin - Marumaro - Rank 8" : 972,
    # Class Assassin - Shu
    "Class Assassin - Shu - Rank 11" : 973,
    "Class Assassin - Shu - Rank 14" : 974,
    "Class Assassin - Shu - Rank 17" : 975,
    "Class Assassin - Shu - Rank 2" : 976,
    "Class Assassin - Shu - Rank 20" : 977,
    "Class Assassin - Shu - Rank 23" : 978,
    "Class Assassin - Shu - Rank 26" : 979,
    "Class Assassin - Shu - Rank 29" : 980,
    "Class Assassin - Shu - Rank 32" : 981,
    "Class Assassin - Shu - Rank 35" : 982,
    "Class Assassin - Shu - Rank 5" : 983,
    "Class Assassin - Shu - Rank 8" : 984,
    # Class Assassin - Zola
    "Class Assassin - Zola - Rank 11" : 985,
    "Class Assassin - Zola - Rank 14" : 986,
    "Class Assassin - Zola - Rank 17" : 987,
    "Class Assassin - Zola - Rank 2" : 988,
    "Class Assassin - Zola - Rank 20" : 989,
    "Class Assassin - Zola - Rank 23" : 990,
    "Class Assassin - Zola - Rank 26" : 991,
    "Class Assassin - Zola - Rank 29" : 992,
    "Class Assassin - Zola - Rank 32" : 993,
    "Class Assassin - Zola - Rank 35" : 994,
    "Class Assassin - Zola - Rank 5" : 995,
    "Class Assassin - Zola - Rank 8" : 996,
    # Class Barrier Magic - Jiro
    "Class Barrier Magic - Jiro - Rank 12" : 997,
    "Class Barrier Magic - Jiro - Rank 15" : 998,
    "Class Barrier Magic - Jiro - Rank 18" : 999,
    "Class Barrier Magic - Jiro - Rank 21" : 1000,
    "Class Barrier Magic - Jiro - Rank 24" : 1001,
    "Class Barrier Magic - Jiro - Rank 27" : 1002,
    "Class Barrier Magic - Jiro - Rank 3" : 1003,
    "Class Barrier Magic - Jiro - Rank 30" : 1004,
    "Class Barrier Magic - Jiro - Rank 50" : 1005,
    "Class Barrier Magic - Jiro - Rank 6" : 1006,
    "Class Barrier Magic - Jiro - Rank 9" : 1007,
    # Class Barrier Magic - Kluke
    "Class Barrier Magic - Kluke - Rank 12" : 1008,
    "Class Barrier Magic - Kluke - Rank 15" : 1009,
    "Class Barrier Magic - Kluke - Rank 18" : 1010,
    "Class Barrier Magic - Kluke - Rank 21" : 1011,
    "Class Barrier Magic - Kluke - Rank 24" : 1012,
    "Class Barrier Magic - Kluke - Rank 27" : 1013,
    "Class Barrier Magic - Kluke - Rank 3" : 1014,
    "Class Barrier Magic - Kluke - Rank 30" : 1015,
    "Class Barrier Magic - Kluke - Rank 50" : 1016,
    "Class Barrier Magic - Kluke - Rank 6" : 1017,
    "Class Barrier Magic - Kluke - Rank 9" : 1018,
    # Class Barrier Magic - Marumaro
    "Class Barrier Magic - Marumaro - Rank 12" : 1019,
    "Class Barrier Magic - Marumaro - Rank 15" : 1020,
    "Class Barrier Magic - Marumaro - Rank 18" : 1021,
    "Class Barrier Magic - Marumaro - Rank 21" : 1022,
    "Class Barrier Magic - Marumaro - Rank 24" : 1023,
    "Class Barrier Magic - Marumaro - Rank 27" : 1024,
    "Class Barrier Magic - Marumaro - Rank 3" : 1025,
    "Class Barrier Magic - Marumaro - Rank 30" : 1026,
    "Class Barrier Magic - Marumaro - Rank 50" : 1027,
    "Class Barrier Magic - Marumaro - Rank 6" : 1028,
    "Class Barrier Magic - Marumaro - Rank 9" : 1029,
    # Class Barrier Magic - Shu
    "Class Barrier Magic - Shu - Rank 12" : 1030,
    "Class Barrier Magic - Shu - Rank 15" : 1031,
    "Class Barrier Magic - Shu - Rank 18" : 1032,
    "Class Barrier Magic - Shu - Rank 21" : 1033,
    "Class Barrier Magic - Shu - Rank 24" : 1034,
    "Class Barrier Magic - Shu - Rank 27" : 1035,
    "Class Barrier Magic - Shu - Rank 3" : 1036,
    "Class Barrier Magic - Shu - Rank 30" : 1037,
    "Class Barrier Magic - Shu - Rank 50" : 1038,
    "Class Barrier Magic - Shu - Rank 6" : 1039,
    "Class Barrier Magic - Shu - Rank 9" : 1040,
    # Class Barrier Magic - Zola
    "Class Barrier Magic - Zola - Rank 12" : 1041,
    "Class Barrier Magic - Zola - Rank 15" : 1042,
    "Class Barrier Magic - Zola - Rank 18" : 1043,
    "Class Barrier Magic - Zola - Rank 21" : 1044,
    "Class Barrier Magic - Zola - Rank 24" : 1045,
    "Class Barrier Magic - Zola - Rank 27" : 1046,
    "Class Barrier Magic - Zola - Rank 3" : 1047,
    "Class Barrier Magic - Zola - Rank 30" : 1048,
    "Class Barrier Magic - Zola - Rank 50" : 1049,
    "Class Barrier Magic - Zola - Rank 6" : 1050,
    "Class Barrier Magic - Zola - Rank 9" : 1051,
    # Class Black Magic - Jiro
    "Class Black Magic - Jiro - Rank 12" : 1052,
    "Class Black Magic - Jiro - Rank 16" : 1053,
    "Class Black Magic - Jiro - Rank 20" : 1054,
    "Class Black Magic - Jiro - Rank 24" : 1055,
    "Class Black Magic - Jiro - Rank 28" : 1056,
    "Class Black Magic - Jiro - Rank 32" : 1057,
    "Class Black Magic - Jiro - Rank 36" : 1058,
    "Class Black Magic - Jiro - Rank 4" : 1059,
    "Class Black Magic - Jiro - Rank 8" : 1060,
    # Class Black Magic - Kluke
    "Class Black Magic - Kluke - Rank 12" : 1061,
    "Class Black Magic - Kluke - Rank 16" : 1062,
    "Class Black Magic - Kluke - Rank 20" : 1063,
    "Class Black Magic - Kluke - Rank 24" : 1064,
    "Class Black Magic - Kluke - Rank 28" : 1065,
    "Class Black Magic - Kluke - Rank 32" : 1066,
    "Class Black Magic - Kluke - Rank 36" : 1067,
    "Class Black Magic - Kluke - Rank 4" : 1068,
    "Class Black Magic - Kluke - Rank 8" : 1069,
    # Class Black Magic - Marumaro
    "Class Black Magic - Marumaro - Rank 12" : 1070,
    "Class Black Magic - Marumaro - Rank 16" : 1071,
    "Class Black Magic - Marumaro - Rank 20" : 1072,
    "Class Black Magic - Marumaro - Rank 24" : 1073,
    "Class Black Magic - Marumaro - Rank 28" : 1074,
    "Class Black Magic - Marumaro - Rank 32" : 1075,
    "Class Black Magic - Marumaro - Rank 36" : 1076,
    "Class Black Magic - Marumaro - Rank 4" : 1077,
    "Class Black Magic - Marumaro - Rank 8" : 1078,
    # Class Black Magic - Shu
    "Class Black Magic - Shu - Rank 12" : 1079,
    "Class Black Magic - Shu - Rank 16" : 1080,
    "Class Black Magic - Shu - Rank 20" : 1081,
    "Class Black Magic - Shu - Rank 24" : 1082,
    "Class Black Magic - Shu - Rank 28" : 1083,
    "Class Black Magic - Shu - Rank 32" : 1084,
    "Class Black Magic - Shu - Rank 36" : 1085,
    "Class Black Magic - Shu - Rank 4" : 1086,
    "Class Black Magic - Shu - Rank 8" : 1087,
    # Class Black Magic - Zola
    "Class Black Magic - Zola - Rank 12" : 1088,
    "Class Black Magic - Zola - Rank 16" : 1089,
    "Class Black Magic - Zola - Rank 20" : 1090,
    "Class Black Magic - Zola - Rank 24" : 1091,
    "Class Black Magic - Zola - Rank 28" : 1092,
    "Class Black Magic - Zola - Rank 32" : 1093,
    "Class Black Magic - Zola - Rank 36" : 1094,
    "Class Black Magic - Zola - Rank 4" : 1095,
    "Class Black Magic - Zola - Rank 8" : 1096,
    # Class Generalist - Jiro
    "Class Generalist - Jiro - Rank 11" : 1097,
    "Class Generalist - Jiro - Rank 15" : 1098,
    "Class Generalist - Jiro - Rank 18" : 1099,
    "Class Generalist - Jiro - Rank 22" : 1100,
    "Class Generalist - Jiro - Rank 25" : 1101,
    "Class Generalist - Jiro - Rank 29" : 1102,
    "Class Generalist - Jiro - Rank 32" : 1103,
    "Class Generalist - Jiro - Rank 36" : 1104,
    "Class Generalist - Jiro - Rank 4" : 1105,
    "Class Generalist - Jiro - Rank 8" : 1106,
    # Class Generalist - Kluke
    "Class Generalist - Kluke - Rank 11" : 1107,
    "Class Generalist - Kluke - Rank 15" : 1108,
    "Class Generalist - Kluke - Rank 18" : 1109,
    "Class Generalist - Kluke - Rank 22" : 1110,
    "Class Generalist - Kluke - Rank 25" : 1111,
    "Class Generalist - Kluke - Rank 29" : 1112,
    "Class Generalist - Kluke - Rank 32" : 1113,
    "Class Generalist - Kluke - Rank 36" : 1114,
    "Class Generalist - Kluke - Rank 4" : 1115,
    "Class Generalist - Kluke - Rank 8" : 1116,
    # Class Generalist - Marumaro
    "Class Generalist - Marumaro - Rank 11" : 1117,
    "Class Generalist - Marumaro - Rank 15" : 1118,
    "Class Generalist - Marumaro - Rank 18" : 1119,
    "Class Generalist - Marumaro - Rank 22" : 1120,
    "Class Generalist - Marumaro - Rank 25" : 1121,
    "Class Generalist - Marumaro - Rank 29" : 1122,
    "Class Generalist - Marumaro - Rank 32" : 1123,
    "Class Generalist - Marumaro - Rank 36" : 1124,
    "Class Generalist - Marumaro - Rank 4" : 1125,
    "Class Generalist - Marumaro - Rank 8" : 1126,
    # Class Generalist - Shu
    "Class Generalist - Shu - Rank 11" : 1127,
    "Class Generalist - Shu - Rank 15" : 1128,
    "Class Generalist - Shu - Rank 18" : 1129,
    "Class Generalist - Shu - Rank 22" : 1130,
    "Class Generalist - Shu - Rank 25" : 1131,
    "Class Generalist - Shu - Rank 29" : 1132,
    "Class Generalist - Shu - Rank 32" : 1133,
    "Class Generalist - Shu - Rank 36" : 1134,
    "Class Generalist - Shu - Rank 4" : 1135,
    "Class Generalist - Shu - Rank 8" : 1136,
    # Class Generalist - Zola
    "Class Generalist - Zola - Rank 11" : 1137,
    "Class Generalist - Zola - Rank 15" : 1138,
    "Class Generalist - Zola - Rank 18" : 1139,
    "Class Generalist - Zola - Rank 22" : 1140,
    "Class Generalist - Zola - Rank 25" : 1141,
    "Class Generalist - Zola - Rank 29" : 1142,
    "Class Generalist - Zola - Rank 32" : 1143,
    "Class Generalist - Zola - Rank 36" : 1144,
    "Class Generalist - Zola - Rank 4" : 1145,
    "Class Generalist - Zola - Rank 8" : 1146,
    # Class Guardian - Jiro
    "Class Guardian - Jiro - Rank 12" : 1147,
    "Class Guardian - Jiro - Rank 15" : 1148,
    "Class Guardian - Jiro - Rank 18" : 1149,
    "Class Guardian - Jiro - Rank 21" : 1150,
    "Class Guardian - Jiro - Rank 24" : 1151,
    "Class Guardian - Jiro - Rank 27" : 1152,
    "Class Guardian - Jiro - Rank 3" : 1153,
    "Class Guardian - Jiro - Rank 30" : 1154,
    "Class Guardian - Jiro - Rank 33" : 1155,
    "Class Guardian - Jiro - Rank 6" : 1156,
    "Class Guardian - Jiro - Rank 9" : 1157,
    # Class Guardian - Kluke
    "Class Guardian - Kluke - Rank 12" : 1158,
    "Class Guardian - Kluke - Rank 15" : 1159,
    "Class Guardian - Kluke - Rank 18" : 1160,
    "Class Guardian - Kluke - Rank 21" : 1161,
    "Class Guardian - Kluke - Rank 24" : 1162,
    "Class Guardian - Kluke - Rank 27" : 1163,
    "Class Guardian - Kluke - Rank 3" : 1164,
    "Class Guardian - Kluke - Rank 30" : 1165,
    "Class Guardian - Kluke - Rank 33" : 1166,
    "Class Guardian - Kluke - Rank 6" : 1167,
    "Class Guardian - Kluke - Rank 9" : 1168,
    # Class Guardian - Marumaro
    "Class Guardian - Marumaro - Rank 12" : 1169,
    "Class Guardian - Marumaro - Rank 15" : 1170,
    "Class Guardian - Marumaro - Rank 18" : 1171,
    "Class Guardian - Marumaro - Rank 21" : 1172,
    "Class Guardian - Marumaro - Rank 24" : 1173,
    "Class Guardian - Marumaro - Rank 27" : 1174,
    "Class Guardian - Marumaro - Rank 3" : 1175,
    "Class Guardian - Marumaro - Rank 30" : 1176,
    "Class Guardian - Marumaro - Rank 33" : 1177,
    "Class Guardian - Marumaro - Rank 6" : 1178,
    "Class Guardian - Marumaro - Rank 9" : 1179,
    # Class Guardian - Shu
    "Class Guardian - Shu - Rank 12" : 1180,
    "Class Guardian - Shu - Rank 15" : 1181,
    "Class Guardian - Shu - Rank 18" : 1182,
    "Class Guardian - Shu - Rank 21" : 1183,
    "Class Guardian - Shu - Rank 24" : 1184,
    "Class Guardian - Shu - Rank 27" : 1185,
    "Class Guardian - Shu - Rank 3" : 1186,
    "Class Guardian - Shu - Rank 30" : 1187,
    "Class Guardian - Shu - Rank 33" : 1188,
    "Class Guardian - Shu - Rank 6" : 1189,
    "Class Guardian - Shu - Rank 9" : 1190,
    # Class Guardian - Zola
    "Class Guardian - Zola - Rank 12" : 1191,
    "Class Guardian - Zola - Rank 15" : 1192,
    "Class Guardian - Zola - Rank 18" : 1193,
    "Class Guardian - Zola - Rank 21" : 1194,
    "Class Guardian - Zola - Rank 24" : 1195,
    "Class Guardian - Zola - Rank 27" : 1196,
    "Class Guardian - Zola - Rank 3" : 1197,
    "Class Guardian - Zola - Rank 30" : 1198,
    "Class Guardian - Zola - Rank 33" : 1199,
    "Class Guardian - Zola - Rank 6" : 1200,
    "Class Guardian - Zola - Rank 9" : 1201,
    # Class Monk - Jiro
    "Class Monk - Jiro - Rank 10" : 1202,
    "Class Monk - Jiro - Rank 13" : 1203,
    "Class Monk - Jiro - Rank 16" : 1204,
    "Class Monk - Jiro - Rank 19" : 1205,
    "Class Monk - Jiro - Rank 22" : 1206,
    "Class Monk - Jiro - Rank 25" : 1207,
    "Class Monk - Jiro - Rank 28" : 1208,
    "Class Monk - Jiro - Rank 31" : 1209,
    "Class Monk - Jiro - Rank 4" : 1210,
    "Class Monk - Jiro - Rank 7" : 1211,
    # Class Monk - Kluke
    "Class Monk - Kluke - Rank 10" : 1212,
    "Class Monk - Kluke - Rank 13" : 1213,
    "Class Monk - Kluke - Rank 16" : 1214,
    "Class Monk - Kluke - Rank 19" : 1215,
    "Class Monk - Kluke - Rank 22" : 1216,
    "Class Monk - Kluke - Rank 25" : 1217,
    "Class Monk - Kluke - Rank 28" : 1218,
    "Class Monk - Kluke - Rank 31" : 1219,
    "Class Monk - Kluke - Rank 4" : 1220,
    "Class Monk - Kluke - Rank 7" : 1221,
    # Class Monk - Marumaro
    "Class Monk - Marumaro - Rank 10" : 1222,
    "Class Monk - Marumaro - Rank 13" : 1223,
    "Class Monk - Marumaro - Rank 16" : 1224,
    "Class Monk - Marumaro - Rank 19" : 1225,
    "Class Monk - Marumaro - Rank 22" : 1226,
    "Class Monk - Marumaro - Rank 25" : 1227,
    "Class Monk - Marumaro - Rank 28" : 1228,
    "Class Monk - Marumaro - Rank 31" : 1229,
    "Class Monk - Marumaro - Rank 4" : 1230,
    "Class Monk - Marumaro - Rank 7" : 1231,
    # Class Monk - Shu
    "Class Monk - Shu - Rank 10" : 1232,
    "Class Monk - Shu - Rank 13" : 1233,
    "Class Monk - Shu - Rank 16" : 1234,
    "Class Monk - Shu - Rank 19" : 1235,
    "Class Monk - Shu - Rank 22" : 1236,
    "Class Monk - Shu - Rank 25" : 1237,
    "Class Monk - Shu - Rank 28" : 1238,
    "Class Monk - Shu - Rank 31" : 1239,
    "Class Monk - Shu - Rank 4" : 1240,
    "Class Monk - Shu - Rank 7" : 1241,
    # Class Monk - Zola
    "Class Monk - Zola - Rank 10" : 1242,
    "Class Monk - Zola - Rank 13" : 1243,
    "Class Monk - Zola - Rank 16" : 1244,
    "Class Monk - Zola - Rank 19" : 1245,
    "Class Monk - Zola - Rank 22" : 1246,
    "Class Monk - Zola - Rank 25" : 1247,
    "Class Monk - Zola - Rank 28" : 1248,
    "Class Monk - Zola - Rank 31" : 1249,
    "Class Monk - Zola - Rank 4" : 1250,
    "Class Monk - Zola - Rank 7" : 1251,
    # Class Support Magic - Jiro
    "Class Support Magic - Jiro - Rank 11" : 1252,
    "Class Support Magic - Jiro - Rank 15" : 1253,
    "Class Support Magic - Jiro - Rank 19" : 1254,
    "Class Support Magic - Jiro - Rank 23" : 1255,
    "Class Support Magic - Jiro - Rank 27" : 1256,
    "Class Support Magic - Jiro - Rank 3" : 1257,
    "Class Support Magic - Jiro - Rank 31" : 1258,
    "Class Support Magic - Jiro - Rank 35" : 1259,
    "Class Support Magic - Jiro - Rank 7" : 1260,
    # Class Support Magic - Kluke
    "Class Support Magic - Kluke - Rank 11" : 1261,
    "Class Support Magic - Kluke - Rank 15" : 1262,
    "Class Support Magic - Kluke - Rank 19" : 1263,
    "Class Support Magic - Kluke - Rank 23" : 1264,
    "Class Support Magic - Kluke - Rank 27" : 1265,
    "Class Support Magic - Kluke - Rank 3" : 1266,
    "Class Support Magic - Kluke - Rank 31" : 1267,
    "Class Support Magic - Kluke - Rank 35" : 1268,
    "Class Support Magic - Kluke - Rank 7" : 1269,
    # Class Support Magic - Marumaro
    "Class Support Magic - Marumaro - Rank 11" : 1270,
    "Class Support Magic - Marumaro - Rank 15" : 1271,
    "Class Support Magic - Marumaro - Rank 19" : 1272,
    "Class Support Magic - Marumaro - Rank 23" : 1273,
    "Class Support Magic - Marumaro - Rank 27" : 1274,
    "Class Support Magic - Marumaro - Rank 3" : 1275,
    "Class Support Magic - Marumaro - Rank 31" : 1276,
    "Class Support Magic - Marumaro - Rank 35" : 1277,
    "Class Support Magic - Marumaro - Rank 7" : 1278,
    # Class Support Magic - Shu
    "Class Support Magic - Shu - Rank 11" : 1279,
    "Class Support Magic - Shu - Rank 15" : 1280,
    "Class Support Magic - Shu - Rank 19" : 1281,
    "Class Support Magic - Shu - Rank 23" : 1282,
    "Class Support Magic - Shu - Rank 27" : 1283,
    "Class Support Magic - Shu - Rank 3" : 1284,
    "Class Support Magic - Shu - Rank 31" : 1285,
    "Class Support Magic - Shu - Rank 35" : 1286,
    "Class Support Magic - Shu - Rank 7" : 1287,
    # Class Support Magic - Zola
    "Class Support Magic - Zola - Rank 11" : 1288,
    "Class Support Magic - Zola - Rank 15" : 1289,
    "Class Support Magic - Zola - Rank 19" : 1290,
    "Class Support Magic - Zola - Rank 23" : 1291,
    "Class Support Magic - Zola - Rank 27" : 1292,
    "Class Support Magic - Zola - Rank 3" : 1293,
    "Class Support Magic - Zola - Rank 31" : 1294,
    "Class Support Magic - Zola - Rank 35" : 1295,
    "Class Support Magic - Zola - Rank 7" : 1296,
    # Class Sword Master - Jiro
    "Class Sword Master - Jiro - Rank 11" : 1297,
    "Class Sword Master - Jiro - Rank 14" : 1298,
    "Class Sword Master - Jiro - Rank 17" : 1299,
    "Class Sword Master - Jiro - Rank 2" : 1300,
    "Class Sword Master - Jiro - Rank 20" : 1301,
    "Class Sword Master - Jiro - Rank 23" : 1302,
    "Class Sword Master - Jiro - Rank 26" : 1303,
    "Class Sword Master - Jiro - Rank 29" : 1304,
    "Class Sword Master - Jiro - Rank 32" : 1305,
    "Class Sword Master - Jiro - Rank 5" : 1306,
    "Class Sword Master - Jiro - Rank 8" : 1307,
    # Class Sword Master - Kluke
    "Class Sword Master - Kluke - Rank 11" : 1308,
    "Class Sword Master - Kluke - Rank 14" : 1309,
    "Class Sword Master - Kluke - Rank 17" : 1310,
    "Class Sword Master - Kluke - Rank 2" : 1311,
    "Class Sword Master - Kluke - Rank 20" : 1312,
    "Class Sword Master - Kluke - Rank 23" : 1313,
    "Class Sword Master - Kluke - Rank 26" : 1314,
    "Class Sword Master - Kluke - Rank 29" : 1315,
    "Class Sword Master - Kluke - Rank 32" : 1316,
    "Class Sword Master - Kluke - Rank 5" : 1317,
    "Class Sword Master - Kluke - Rank 8" : 1318,
    # Class Sword Master - Marumaro
    "Class Sword Master - Marumaro - Rank 11" : 1319,
    "Class Sword Master - Marumaro - Rank 14" : 1320,
    "Class Sword Master - Marumaro - Rank 17" : 1321,
    "Class Sword Master - Marumaro - Rank 2" : 1322,
    "Class Sword Master - Marumaro - Rank 20" : 1323,
    "Class Sword Master - Marumaro - Rank 23" : 1324,
    "Class Sword Master - Marumaro - Rank 26" : 1325,
    "Class Sword Master - Marumaro - Rank 29" : 1326,
    "Class Sword Master - Marumaro - Rank 32" : 1327,
    "Class Sword Master - Marumaro - Rank 5" : 1328,
    "Class Sword Master - Marumaro - Rank 8" : 1329,
    # Class Sword Master - Shu
    "Class Sword Master - Shu - Rank 11" : 1330,
    "Class Sword Master - Shu - Rank 14" : 1331,
    "Class Sword Master - Shu - Rank 17" : 1332,
    "Class Sword Master - Shu - Rank 2" : 1333,
    "Class Sword Master - Shu - Rank 20" : 1334,
    "Class Sword Master - Shu - Rank 23" : 1335,
    "Class Sword Master - Shu - Rank 26" : 1336,
    "Class Sword Master - Shu - Rank 29" : 1337,
    "Class Sword Master - Shu - Rank 32" : 1338,
    "Class Sword Master - Shu - Rank 5" : 1339,
    "Class Sword Master - Shu - Rank 8" : 1340,
    # Class Sword Master - Zola
    "Class Sword Master - Zola - Rank 11" : 1341,
    "Class Sword Master - Zola - Rank 14" : 1342,
    "Class Sword Master - Zola - Rank 17" : 1343,
    "Class Sword Master - Zola - Rank 2" : 1344,
    "Class Sword Master - Zola - Rank 20" : 1345,
    "Class Sword Master - Zola - Rank 23" : 1346,
    "Class Sword Master - Zola - Rank 26" : 1347,
    "Class Sword Master - Zola - Rank 29" : 1348,
    "Class Sword Master - Zola - Rank 32" : 1349,
    "Class Sword Master - Zola - Rank 5" : 1350,
    "Class Sword Master - Zola - Rank 8" : 1351,
    # Class White Magic - Jiro
    "Class White Magic - Jiro - Rank 12" : 1352,
    "Class White Magic - Jiro - Rank 15" : 1353,
    "Class White Magic - Jiro - Rank 18" : 1354,
    "Class White Magic - Jiro - Rank 21" : 1355,
    "Class White Magic - Jiro - Rank 24" : 1356,
    "Class White Magic - Jiro - Rank 27" : 1357,
    "Class White Magic - Jiro - Rank 3" : 1358,
    "Class White Magic - Jiro - Rank 30" : 1359,
    "Class White Magic - Jiro - Rank 33" : 1360,
    "Class White Magic - Jiro - Rank 6" : 1361,
    "Class White Magic - Jiro - Rank 9" : 1362,
    # Class White Magic - Kluke
    "Class White Magic - Kluke - Rank 12" : 1363,
    "Class White Magic - Kluke - Rank 15" : 1364,
    "Class White Magic - Kluke - Rank 18" : 1365,
    "Class White Magic - Kluke - Rank 21" : 1366,
    "Class White Magic - Kluke - Rank 24" : 1367,
    "Class White Magic - Kluke - Rank 27" : 1368,
    "Class White Magic - Kluke - Rank 3" : 1369,
    "Class White Magic - Kluke - Rank 30" : 1370,
    "Class White Magic - Kluke - Rank 33" : 1371,
    "Class White Magic - Kluke - Rank 6" : 1372,
    "Class White Magic - Kluke - Rank 9" : 1373,
    # Class White Magic - Marumaro
    "Class White Magic - Marumaro - Rank 12" : 1374,
    "Class White Magic - Marumaro - Rank 15" : 1375,
    "Class White Magic - Marumaro - Rank 18" : 1376,
    "Class White Magic - Marumaro - Rank 21" : 1377,
    "Class White Magic - Marumaro - Rank 24" : 1378,
    "Class White Magic - Marumaro - Rank 27" : 1379,
    "Class White Magic - Marumaro - Rank 3" : 1380,
    "Class White Magic - Marumaro - Rank 30" : 1381,
    "Class White Magic - Marumaro - Rank 33" : 1382,
    "Class White Magic - Marumaro - Rank 6" : 1383,
    "Class White Magic - Marumaro - Rank 9" : 1384,
    # Class White Magic - Shu
    "Class White Magic - Shu - Rank 12" : 1385,
    "Class White Magic - Shu - Rank 15" : 1386,
    "Class White Magic - Shu - Rank 18" : 1387,
    "Class White Magic - Shu - Rank 21" : 1388,
    "Class White Magic - Shu - Rank 24" : 1389,
    "Class White Magic - Shu - Rank 27" : 1390,
    "Class White Magic - Shu - Rank 3" : 1391,
    "Class White Magic - Shu - Rank 30" : 1392,
    "Class White Magic - Shu - Rank 33" : 1393,
    "Class White Magic - Shu - Rank 6" : 1394,
    "Class White Magic - Shu - Rank 9" : 1395,
    # Class White Magic - Zola
    "Class White Magic - Zola - Rank 12" : 1396,
    "Class White Magic - Zola - Rank 15" : 1397,
    "Class White Magic - Zola - Rank 18" : 1398,
    "Class White Magic - Zola - Rank 21" : 1399,
    "Class White Magic - Zola - Rank 24" : 1400,
    "Class White Magic - Zola - Rank 27" : 1401,
    "Class White Magic - Zola - Rank 3" : 1402,
    "Class White Magic - Zola - Rank 30" : 1403,
    "Class White Magic - Zola - Rank 33" : 1404,
    "Class White Magic - Zola - Rank 6" : 1405,
    "Class White Magic - Zola - Rank 9" : 1406,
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
        map_drill_machine_2f = world.get_region("Drill Machine - 2F")
        map_nenes_fortress_4f_hallway = world.get_region("Nene's Fortress - 4F Hallway")
        map_sea_cube_level_1 = world.get_region("Sea Cube - Level 1")
        map_lago_village_marumaros_house_basement = world.get_region("Lago Village Marumaro's House - Basement")
        map_drill_machine_cockpit = world.get_region("Drill Machine - Cockpit")
        map_baroy_town_waiting_room_1f = world.get_region("Baroy Town Waiting Room - 1F")
        map_baroy_town_temple_basement = world.get_region("Baroy Town - Temple Basement")
        map_jibral_castle_inner_courtyard_inn_1f = world.get_region("Jibral Castle - Inner Courtyard Inn - 1F")
        map_alumaru_village_inn_1f = world.get_region("Alumaru Village Inn - 1F")
        map_alumaru_village_surasuras_friends_house = world.get_region("Alumaru Village Sura-Sura's Friend's House")
        map_upper_mecha_base_2f = world.get_region("Upper Mecha Base - 2F")
        map_world_wire_highlands = world.get_region("World - Wire Highlands")
        map_world_coastal_road = world.get_region("World - Coastal Road")
        map_noluta_village = world.get_region("Noluta Village")
        map_lot_wilderness_west = world.get_region("Lot Wilderness - West")
        map_upper_mecha_base_3f = world.get_region("Upper Mecha Base - 3F")
        map_primitive_cube = world.get_region("Primitive Cube")
        map_lago_village_plantlovers_house_basement = world.get_region("Lago Village Plant-Lover's House - Basement")
        map_jibral_castle_town_rare_accessory_shop = world.get_region("Jibral Castle Town Rare Accessory Shop")
        map_primitive_cube_level_1 = world.get_region("Primitive Cube - Level 1")
        map_village_cube_small_house = world.get_region("Village Cube Small House")
        map_pachess_town_underground_lasercontrol_facility = world.get_region("Pachess Town - Underground Laser-Control Facility")
        map_jibral_castle_rooftop = world.get_region("Jibral Castle - Rooftop")
        map_drill_machine_1f = world.get_region("Drill Machine - 1F")
        map_world_wetlands = world.get_region("World - Wetlands")
        map_mountain_cube = world.get_region("Mountain Cube")
        map_ancient_hospital_ruins_3f = world.get_region("Ancient Hospital Ruins - 3F")
        map_undersea_caverns = world.get_region("Undersea Caverns")
        map_devour_village_old_ladys_house_1f = world.get_region("Devour Village Old Lady's House - 1F")
        map_world_northern_lal_mountains = world.get_region("World - Northern Lal Mountains")
        map_lago_village_marumaros_house_1f = world.get_region("Lago Village Marumaro's House - 1F")
        map_world_western_deserted_island = world.get_region("World - Western Deserted Island")
        map_kelaso_village_underground = world.get_region("Kelaso Village - Underground")
        map_world_noluta_village_west = world.get_region("World - Noluta Village - West")
        map_nenes_fortress_4f_machine_chamber = world.get_region("Nene's Fortress - 4F Machine Chamber")
        map_jibral_castle_town_vase_workshop = world.get_region("Jibral Castle Town Vase Workshop")
        map_jibral_castle_2f_hallway = world.get_region("Jibral Castle - 2F Hallway")
        map_sheep_tribe_camp_lal_mountains = world.get_region("Sheep Tribe Camp - Lal Mountains")
        map_nenes_fortress_1f_hallway = world.get_region("Nene's Fortress - 1F Hallway")
        map_world_giant_ice_mountains = world.get_region("World - Giant Ice Mountains")
        map_world_jibral_highlands = world.get_region("World - Jibral Highlands")
        map_world_near_jibral_castle = world.get_region("World - Near Jibral Castle")
        map_pachess_town_farmers_house = world.get_region("Pachess Town Farmer's House")
        map_flying_fortress_1f = world.get_region("Flying Fortress - 1F")
        map_pachess_town_large_familys_house = world.get_region("Pachess Town Large Family's House")
        map_world_canyon_east = world.get_region("World - Canyon - East")
        map_ancient_hospital_ruins_entrance = world.get_region("Ancient Hospital Ruins - Entrance")
        map_flying_fortress_deck = world.get_region("Flying Fortress - Deck")
        map_talta_village_camp_item_merchants_tent = world.get_region("Talta Village Camp Item Merchant's Tent")
        map_devour_village_private_house = world.get_region("Devour Village Private House")
        map_upper_mecha_base_4f = world.get_region("Upper Mecha Base - 4F")
        map_noluta_village_spell_and_accessory_shop = world.get_region("Noluta Village Spell and Accessory Shop")
        map_world_mechat_dock = world.get_region("World - Mechat Dock")
        map_ancient_hospital_ruins_hall = world.get_region("Ancient Hospital Ruins - Hall")
        map_flying_fortress_warp_device_hall = world.get_region("Flying Fortress - Warp Device Hall")
        map_baroy_town_house_by_general_store = world.get_region("Baroy Town House by General Store")
        map_alumaru_village = world.get_region("Alumaru Village")
        map_mural_valley_west = world.get_region("Mural Valley - West")
        map_world_near_aurora_ruins = world.get_region("World - Near Aurora Ruins")
        map_jibral_castle_town_bodyguards_office = world.get_region("Jibral Castle Town Bodyguard's Office")
        map_baroy_town_gate_room_control_room = world.get_region("Baroy Town - Gate Room Control Room")
        map_laser_field = world.get_region("Laser Field")
        map_sheep_tribe_camp_forest = world.get_region("Sheep Tribe Camp - Forest")
        map_pachess_town = world.get_region("Pachess Town")
        map_devour_forest = world.get_region("Devour Forest")
        map_baroy_town_general_store_2f = world.get_region("Baroy Town General Store - 2F")
        map_world_southwestern_deserted_island = world.get_region("World - Southwestern Deserted Island")
        map_lago_village_plantlovers_house_1f = world.get_region("Lago Village Plant-Lover's House - 1F")
        map_lago_village_item_shop = world.get_region("Lago Village Item Shop")
        map_world_exile_forest_north = world.get_region("World - Exile Forest - North")
        map_kelaso_village_underground_feenus_house = world.get_region("Kelaso Village - Underground Feenu's House")
        map_jibral_castle_basement_hallway_mechat_lab = world.get_region("Jibral Castle - Basement Hallway Mechat Lab")
        map_mechat_crash_site = world.get_region("Mechat Crash Site")
        map_baroy_town_waiting_room_2f = world.get_region("Baroy Town Waiting Room - 2F")
        map_dg2503 = world.get_region("dg2503")
        map_world_southern_deserted_island = world.get_region("World - Southern Deserted Island")
        map_sheep_tribe_camp_wilderness = world.get_region("Sheep Tribe Camp - Wilderness")
        map_jibral_castle_town_castle_gate = world.get_region("Jibral Castle Town - Castle Gate")
        map_treasure_storehouse_1b = world.get_region("Treasure Storehouse - 1B")
        map_lago_village = world.get_region("Lago Village")
        map_jibral_castle_3f_hallway_guest_quarters = world.get_region("Jibral Castle - 3F Hallway Guest Quarters")
        map_world_pachess_plateau = world.get_region("World - Pachess Plateau")
        map_talta_village_camp_tent = world.get_region("Talta Village Camp Tent")
        map_lago_village_village_chiefs_house_basement = world.get_region("Lago Village Village Chief's House - Basement")
        map_world_near_mechat_crash_site = world.get_region("World - Near Mechat Crash Site")
        map_jibral_castle_town_bell_tower = world.get_region("Jibral Castle Town - Bell Tower")
        map_nenes_fortress_2f_storm_chamber = world.get_region("Nene's Fortress - 2F Storm Chamber")
        map_lago_village_village_chiefs_house_1f = world.get_region("Lago Village Village Chief's House - 1F")
        map_world_canyon_west = world.get_region("World - Canyon - West")
        map_world_cliff_road = world.get_region("World - Cliff Road")
        map_mecha_base_1f = world.get_region("Mecha Base - 1F")
        map_jibral_castle_town_item_shop = world.get_region("Jibral Castle Town Item Shop")
        map_drill_machine = world.get_region("Drill Machine")
        map_sea_cube_level_3 = world.get_region("Sea Cube - Level 3")
        map_noluta_village_item_shop = world.get_region("Noluta Village Item Shop")
        map_kelaso_village = world.get_region("Kelaso Village")
        map_pachess_town_item_shop = world.get_region("Pachess Town Item Shop")
        map_pachess_town_underground = world.get_region("Pachess Town - Underground")
        map_talta_village_private_house = world.get_region("Talta Village Private House")
        map_mechat_dock = world.get_region("Mechat Dock")
        map_world_exile_forest = world.get_region("World - Exile Forest")
        map_primitive_cube_cauldron_chamber = world.get_region("Primitive Cube - Cauldron Chamber")
        map_jibral_castle_town_house_by_the_fountain = world.get_region("Jibral Castle Town House by the Fountain")
        map_sea_cube_deepest_area = world.get_region("Sea Cube - Deepest Area")
        map_pachess_town_lasercontrol_facility = world.get_region("Pachess Town Laser-Control Facility")
        map_talta_village = world.get_region("Talta Village")
        map_flying_fortress_dock = world.get_region("Flying Fortress - Dock")
        map_jibral_castle_town_cafe_jibral = world.get_region("Jibral Castle Town Cafe Jibral")
        map_castle_cube = world.get_region("Castle Cube")
        map_alumaru_village_shop = world.get_region("Alumaru Village Shop")
        map_baroy_town_inn_1f = world.get_region("Baroy Town Inn - 1F")
        map_pachess_town_pacifists_house = world.get_region("Pachess Town Pacifist's House")
        map_noluta_village_old_mans_house = world.get_region("Noluta Village Old Man's House")
        map_jibral_castle_basement_hallway_soldiers_waiting_quarters = world.get_region("Jibral Castle - Basement Hallway Soldiers' Waiting Quarters")
        map_lago_village_young_couples_house = world.get_region("Lago Village Young Couple's House")
        map_aurora_ruins = world.get_region("Aurora Ruins")
        map_jibral_castle_3f_hallway_kings_quarters = world.get_region("Jibral Castle - 3F Hallway King's Quarters")
        map_nenes_fortress_3f_moon_chamber = world.get_region("Nene's Fortress - 3F Moon Chamber")
        map_primitive_cube_sanctuary_chamber = world.get_region("Primitive Cube - Sanctuary Chamber")
        map_kelaso_village_underground_inn = world.get_region("Kelaso Village - Underground Inn")
        map_talta_village_camp_jiros_family_tent = world.get_region("Talta Village Camp Jiro's Family Tent")
        map_world_gul_highlands = world.get_region("World - Gul Highlands")
        map_world_near_kelaso_village = world.get_region("World - Near Kelaso Village")
        map_nenes_fortress_5f_servant_chamber = world.get_region("Nene's Fortress - 5F Servant Chamber")
        map_world_northern_giant_ice_fields = world.get_region("World - Northern Giant Ice Fields")
        map_world_great_desert = world.get_region("World - Great Desert")
        map_treasure_storehouse = world.get_region("Treasure Storehouse")
        map_flying_fortress = world.get_region("Flying Fortress")
        map_world_lago_village_south = world.get_region("World - Lago Village - South")
        map_wire_highlands = world.get_region("Wire Highlands")
        map_pachess_town_accessory_shop = world.get_region("Pachess Town Accessory Shop")
        map_pachess_town_big_familys_house = world.get_region("Pachess Town Big Family's House")
        map_downloadable_content_map = world.get_region("Downloadable Content Map")
        map_world_giant_snow_fields = world.get_region("World - Giant Snow Fields")
        map_jibral_castle_inner_courtyard_inn_2f = world.get_region("Jibral Castle - Inner Courtyard Inn - 2F")
        map_jibral_castle_basement_hallway = world.get_region("Jibral Castle - Basement Hallway")
        map_sea_cube_level_2 = world.get_region("Sea Cube - Level 2")
        map_upper_mecha_base_1f = world.get_region("Upper Mecha Base - 1F")
        map_world_near_pachess_town = world.get_region("World - Near Pachess Town")
        map_world_western_jibral_plains = world.get_region("World - Western Jibral Plains")
        map_world_road_to_jibral = world.get_region("World - Road to Jibral")
        map_sea_cube_hall = world.get_region("Sea Cube - Hall")
        map_baroy_town_inn_2f = world.get_region("Baroy Town Inn - 2F")
        map_flying_fortress_center_shaft = world.get_region("Flying Fortress - Center Shaft")
        map_alumaru_village_scholars_house = world.get_region("Alumaru Village Scholar's House")
        map_world_devour_forest = world.get_region("World - Devour Forest")
        map_devour_village_spell_shop = world.get_region("Devour Village Spell Shop")
        map_talta_village_jiros_house_2f = world.get_region("Talta Village Jiro's House - 2F")
        map_pachess_town_inn = world.get_region("Pachess Town Inn")
        map_talta_village_jiros_house_1f = world.get_region("Talta Village Jiro's House - 1F")
        map_exile_forest = world.get_region("Exile Forest")
        map_kelaso_village_kelaso_lodge = world.get_region("Kelaso Village Kelaso Lodge")
        map_jibral_castle_2f_hallway_senior_ministers_hall = world.get_region("Jibral Castle - 2F Hallway Senior Minister's Hall")
        map_nenes_fortress_2f_hallway = world.get_region("Nene's Fortress - 2F Hallway")
        map_talta_village_fushiras_workshop = world.get_region("Talta Village Fushira's Workshop")
        map_world_heavy_snow_mountains = world.get_region("World - Heavy Snow Mountains")
        map_jibral_castle_town = world.get_region("Jibral Castle Town")
        map_talta_village_item_shop = world.get_region("Talta Village Item Shop")
        map_giant_snow_fields = world.get_region("Giant Snow Fields")
        map_lago_village_town_hall = world.get_region("Lago Village Town Hall")
        map_baroy_town_house_near_temple = world.get_region("Baroy Town House Near Temple")
        map_alumaru_village_inn_2f = world.get_region("Alumaru Village Inn - 2F")
        map_lago_village_old_mans_house = world.get_region("Lago Village Old Man's House")
        map_mecha_robo_cube = world.get_region("Mecha Robo Cube")
        map_primitive_cube_level_2 = world.get_region("Primitive Cube - Level 2")
        map_world_southern_jibral_plains = world.get_region("World - Southern Jibral Plains")
        map_devour_village = world.get_region("Devour Village")
        map_nenes_fortress_pit = world.get_region("Nene's Fortress - Pit")
        map_world_jibral_mountains = world.get_region("World - Jibral Mountains")
        map_jibral_castle_inner_courtyard = world.get_region("Jibral Castle - Inner Courtyard")
        map_eternal_engine_lab = world.get_region("Eternal Engine Lab")
        map_baroy_town = world.get_region("Baroy Town")
        map_world_eastern_jibral_plains = world.get_region("World - Eastern Jibral Plains")
        map_treasure_storehouse_jeelalas_manor = world.get_region("Treasure Storehouse Jeelala's Manor")
        map_upper_mecha_base_top_floor = world.get_region("Upper Mecha Base - Top Floor")
        map_mural_valley_east = world.get_region("Mural Valley - East")
        map_pachess_town_elders_house = world.get_region("Pachess Town Elder's House")
        map_world_laser_field = world.get_region("World - Laser Field")
        map_talta_village_klukes_house_2f = world.get_region("Talta Village Kluke's House - 2F")
        map_jibral_castle_3f_hallway = world.get_region("Jibral Castle - 3F Hallway")
        map_world_near_ancient_prison = world.get_region("World - Near Ancient Prison")
        map_village_cube = world.get_region("Village Cube")
        map_ancient_factory = world.get_region("Ancient Factory")
        map_jibral_castle_basement_hallway_lounge = world.get_region("Jibral Castle - Basement Hallway Lounge")
        map_underground_river = world.get_region("Underground River")
        map_nenes_fortress_1f_sand_chamber = world.get_region("Nene's Fortress - 1F Sand Chamber")
        map_flying_fortress_2f = world.get_region("Flying Fortress - 2F")
        map_devour_village_private_house_village_outskirts = world.get_region("Devour Village Private House - Village Outskirts")
        map_baroy_town_gate_room_maintenance_room = world.get_region("Baroy Town - Gate Room Maintenance Room")
        map_nenes_fortress_3f_hallway = world.get_region("Nene's Fortress - 3F Hallway")
        map_world_lal_highlands = world.get_region("World - Lal Highlands")
        map_devour_village_old_ladys_house_2f = world.get_region("Devour Village Old Lady's House - 2F")
        map_forest_of_the_dead = world.get_region("Forest of the Dead")
        map_world_northern_jibral_plains = world.get_region("World - Northern Jibral Plains")
        map_ancient_hospital_ruins_2f = world.get_region("Ancient Hospital Ruins - 2F")
        map_glass_spires = world.get_region("Glass Spires")
        map_nenes_fortress_5f_hallway = world.get_region("Nene's Fortress - 5F Hallway")
        map_mecha_base_2f = world.get_region("Mecha Base - 2F")
        map_jibral_castle_town_shady_room = world.get_region("Jibral Castle Town Shady Room")
        map_jibral_castle_2f_hallway_zolas_quarters = world.get_region("Jibral Castle - 2F Hallway Zola's Quarters")
        map_devour_village_inn = world.get_region("Devour Village Inn")
        map_cube_worlds = world.get_region("Cube Worlds")
        map_talta_village_inn = world.get_region("Talta Village Inn")
        map_world_near_noluta_village = world.get_region("World - Near Noluta Village")
        map_ancient_ruins_forest = world.get_region("Ancient Ruins - Forest")
        map_kelaso_village_underground_general_store = world.get_region("Kelaso Village - Underground General Store")
        map_flying_fortress_engine_room_5 = world.get_region("Flying Fortress - Engine Room 5")
        map_jibral_castle_1f_great_hall = world.get_region("Jibral Castle - 1F Great Hall")
        map_ancient_prison_moat = world.get_region("Ancient Prison - Moat")
        map_nenes_fortress_top_floor = world.get_region("Nene's Fortress - Top Floor")
        map_ancient_hospital_ruins_1f = world.get_region("Ancient Hospital Ruins - 1F")
        map_jibral_castle_town_spell_and_accessory_shop = world.get_region("Jibral Castle Town Spell and Accessory Shop")
        map_world_gul_mountains = world.get_region("World - Gul Mountains")
        map_world_eastern_lot_wilderness = world.get_region("World - Eastern Lot Wilderness")
        map_world_eastern_deserted_island = world.get_region("World - Eastern Deserted Island")
        map_talta_village_camp = world.get_region("Talta Village Camp")
        map_world_mural_valley = world.get_region("World - Mural Valley")
        map_mecha_base_4f = world.get_region("Mecha Base - 4F")
        map_lot_wilderness_east = world.get_region("Lot Wilderness - East")
        map_jibral_castle_throne_room = world.get_region("Jibral Castle - Throne Room")
        map_world_talta_mountains = world.get_region("World - Talta Mountains")
        map_world_southern_lal_mountains = world.get_region("World - Southern Lal Mountains")
        map_mural_town = world.get_region("Mural Town")
        map_world_near_devour_village = world.get_region("World - Near Devour Village")
        map_world_near_talta_village = world.get_region("World - Near Talta Village")
        map_lago_village_accessory_shop = world.get_region("Lago Village Accessory Shop")
        map_ancient_hospital_ruins_urn_room = world.get_region("Ancient Hospital Ruins - Urn Room")
        map_ancient_ruins_caverns = world.get_region("Ancient Ruins - Caverns")
        map_treasure_storehouse_2b = world.get_region("Treasure Storehouse - 2B")
        map_jibral_castle_2f_hallway_blademasters_waiting_quarters = world.get_region("Jibral Castle - 2F Hallway Blademasters' Waiting Quarters")
        map_drill_machine_3f = world.get_region("Drill Machine - 3F")
        map_road_to_jibral = world.get_region("Road to Jibral")
        map_mecha_base_3f = world.get_region("Mecha Base - 3F")
        map_mecha_base_top_floor = world.get_region("Mecha Base - Top Floor")
        map_primitive_cube_depths = world.get_region("Primitive Cube - Depths")
        map_world_southern_giant_ice_fields = world.get_region("World - Southern Giant Ice Fields")
        map_head_doctors_room = world.get_region("Head Doctor's Room")
        map_world_near_alumaru_village = world.get_region("World - Near Alumaru Village")
        map_world_near_lago_village = world.get_region("World - Near Lago Village")
        map_baroy_town_gate_room = world.get_region("Baroy Town - Gate Room")
        map_jibral_castle_2f_hallway_minister_of_states_hall = world.get_region("Jibral Castle - 2F Hallway Minister of State's Hall")
        map_noluta_village_frados_house = world.get_region("Noluta Village Frado's House")
        map_baroy_town_temple = world.get_region("Baroy Town - Temple")
        map_world_near_slender_rock = world.get_region("World - Near Slender Rock")
        map_world_western_lot_wilderness = world.get_region("World - Western Lot Wilderness")
        map_primitive_cube_controller_chamber = world.get_region("Primitive Cube - Controller Chamber")
        map_baroy_town_rebuilding_garage = world.get_region("Baroy Town Rebuilding Garage")
        map_gul_mountains = world.get_region("Gul Mountains")
        map_world_near_exile_forest = world.get_region("World - Near Exile Forest")
        map_talta_village_shus_house = world.get_region("Talta Village Shu's House")
        map_baroy_town_general_store_1f = world.get_region("Baroy Town General Store - 1F")
        map_world_near_ancient_ruins_forest = world.get_region("World - Near Ancient Ruins - Forest")
        map_noluta_village_inn = world.get_region("Noluta Village Inn")
        map_world_island_of_the_dead = world.get_region("World - Island of the Dead")
        map_devour_village_item_and_accessory_shop = world.get_region("Devour Village Item and Accessory Shop")
        map_pachess_town_mr_bederays_house = world.get_region("Pachess Town Mr. Bederay's House")
        map_jibral_castle_1f_great_hall_kitchen = world.get_region("Jibral Castle - 1F Great Hall Kitchen")
        map_talta_village_klukes_house_1f = world.get_region("Talta Village Kluke's House - 1F")
        map_world_sea = world.get_region("World - Sea")

        map_ancient_ruins_caverns.add_locations(get_location_names_with_ids([
            "Ancient Ruins - Caverns Chest ID #1",
            "Ancient Ruins - Caverns Chest ID #1100",
            "Ancient Ruins - Caverns Chest ID #1101",
            "Ancient Ruins - Caverns Chest ID #1102",
            "Ancient Ruins - Caverns Chest ID #2",
            "Ancient Ruins - Caverns Chest ID #3",
            "Ancient Ruins - Caverns Chest ID #4",
            "Ancient Ruins - Caverns Chest ID #5",
            "Ancient Ruins - Caverns Chest ID #6",
            "Ancient Ruins - Caverns Chest ID #7",
            "Ancient Ruins - Caverns Chest ID #9",
        ]))
        map_flying_fortress.add_locations(get_location_names_with_ids([
            "Flying Fortress Chest ID #10",
            "Flying Fortress Chest ID #11",
            "Flying Fortress Chest ID #12",
            "Flying Fortress Chest ID #13",
            "Flying Fortress Chest ID #14",
        ]))
        map_lot_wilderness_east.add_locations(get_location_names_with_ids([
            "Lot Wilderness - East Chest ID #17",
            "Lot Wilderness - East Chest ID #19",
            "Lot Wilderness - East Chest ID #20",
            "Lot Wilderness - East Chest ID #21",
            "Lot Wilderness - East Chest ID #22",
            "Lot Wilderness - East Chest ID #23",
            "Lot Wilderness - East Chest ID #24",
            "Lot Wilderness - East Chest ID #25",
            "Lot Wilderness - East Chest ID #26",
            "Lot Wilderness - East Chest ID #27",
            "Lot Wilderness - East Chest ID #29",
            "Lot Wilderness - East Chest ID #30",
            "Lot Wilderness - East Chest ID #31",
        ]))
        map_lot_wilderness_west.add_locations(get_location_names_with_ids([
            "Lot Wilderness - West Chest ID #32",
            "Lot Wilderness - West Chest ID #33",
            "Lot Wilderness - West Chest ID #34",
            "Lot Wilderness - West Chest ID #35",
            "Lot Wilderness - West Chest ID #36",
            "Lot Wilderness - West Chest ID #37",
            "Lot Wilderness - West Chest ID #39",
            "Lot Wilderness - West Chest ID #40",
            "Lot Wilderness - West Chest ID #41",
        ]))
        map_drill_machine_1f.add_locations(get_location_names_with_ids([
            "Drill Machine - 1F Chest ID #42",
            "Drill Machine - 1F Chest ID #43",
            "Drill Machine - 1F Chest ID #44",
            "Drill Machine - 1F Chest ID #45",
        ]))
        map_drill_machine_2f.add_locations(get_location_names_with_ids([
            "Drill Machine - 2F Chest ID #47",
            "Drill Machine - 2F Chest ID #48",
            "Drill Machine - 2F Chest ID #49",
            "Drill Machine - 2F Chest ID #50",
            "Drill Machine - 2F Chest ID #51",
        ]))
        map_ancient_hospital_ruins_1f.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - 1F Chest ID #54",
            "Ancient Hospital Ruins - 1F Chest ID #55",
            "Ancient Hospital Ruins - 1F Chest ID #56",
            "Ancient Hospital Ruins - 1F Chest ID #57",
            "Ancient Hospital Ruins - 1F Chest ID #58",
            "Ancient Hospital Ruins - 1F Chest ID #59",
            "Ancient Hospital Ruins - 1F Chest ID #60",
            "Ancient Hospital Ruins - 1F Chest ID #61",
        ]))
        map_ancient_hospital_ruins_2f.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - 2F Chest ID #63",
            "Ancient Hospital Ruins - 2F Chest ID #64",
            "Ancient Hospital Ruins - 2F Chest ID #65",
            "Ancient Hospital Ruins - 2F Chest ID #66",
            "Ancient Hospital Ruins - 2F Chest ID #67",
            "Ancient Hospital Ruins - 2F Chest ID #68",
            "Ancient Hospital Ruins - 2F Chest ID #70",
            "Ancient Hospital Ruins - 2F Chest ID #71",
            "Ancient Hospital Ruins - 2F Chest ID #72",
            "Ancient Hospital Ruins - 2F Chest ID #73",
        ]))
        map_head_doctors_room.add_locations(get_location_names_with_ids([
            "Head Doctor's Room Chest ID #75",
            "Head Doctor's Room Chest ID #76",
        ]))
        map_ancient_hospital_ruins_3f.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - 3F Chest ID #78",
            "Ancient Hospital Ruins - 3F Chest ID #79",
            "Ancient Hospital Ruins - 3F Chest ID #80",
            "Ancient Hospital Ruins - 3F Chest ID #81",
            "Ancient Hospital Ruins - 3F Chest ID #82",
            "Ancient Hospital Ruins - 3F Chest ID #83",
            "Ancient Hospital Ruins - 3F Chest ID #84",
            "Ancient Hospital Ruins - 3F Chest ID #85",
            "Ancient Hospital Ruins - 3F Chest ID #86",
            "Ancient Hospital Ruins - 3F Chest ID #87",
            "Ancient Hospital Ruins - 3F Chest ID #983",
        ]))
        map_ancient_hospital_ruins_hall.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - Hall Chest ID #88",
            "Ancient Hospital Ruins - Hall Chest ID #89",
            "Ancient Hospital Ruins - Hall Chest ID #90",
        ]))
        map_ancient_hospital_ruins_entrance.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - Entrance Chest ID #95",
            "Ancient Hospital Ruins - Entrance Chest ID #96",
        ]))
        map_undersea_caverns.add_locations(get_location_names_with_ids([
            "Undersea Caverns Chest ID #104",
            "Undersea Caverns Chest ID #105",
            "Undersea Caverns Chest ID #107",
            "Undersea Caverns Chest ID #108",
            "Undersea Caverns Chest ID #109",
            "Undersea Caverns Chest ID #110",
            "Undersea Caverns Chest ID #111",
            "Undersea Caverns Chest ID #112",
            "Undersea Caverns Chest ID #113",
            "Undersea Caverns Chest ID #114",
            "Undersea Caverns Chest ID #534",
            "Undersea Caverns Chest ID #97",
        ]))
        map_forest_of_the_dead.add_locations(get_location_names_with_ids([
            "Forest of the Dead Chest ID #115",
            "Forest of the Dead Chest ID #118",
            "Forest of the Dead Chest ID #119",
            "Forest of the Dead Chest ID #120",
            "Forest of the Dead Chest ID #121",
            "Forest of the Dead Chest ID #122",
            "Forest of the Dead Chest ID #123",
            "Forest of the Dead Chest ID #124",
            "Forest of the Dead Chest ID #125",
            "Forest of the Dead Chest ID #126",
            "Forest of the Dead Chest ID #127",
            "Forest of the Dead Chest ID #128",
            "Forest of the Dead Chest ID #129",
            "Forest of the Dead Chest ID #130",
            "Forest of the Dead Chest ID #131",
            "Forest of the Dead Chest ID #132",
            "Forest of the Dead Chest ID #134",
            "Forest of the Dead Chest ID #135",
            "Forest of the Dead Chest ID #137",
            "Forest of the Dead Chest ID #138",
            "Forest of the Dead Chest ID #140",
            "Forest of the Dead Chest ID #142",
            "Forest of the Dead Chest ID #144",
            "Forest of the Dead Chest ID #145",
        ]))
        map_gul_mountains.add_locations(get_location_names_with_ids([
            "Gul Mountains Chest ID #147",
            "Gul Mountains Chest ID #148",
            "Gul Mountains Chest ID #149",
            "Gul Mountains Chest ID #150",
            "Gul Mountains Chest ID #151",
            "Gul Mountains Chest ID #152",
            "Gul Mountains Chest ID #153",
            "Gul Mountains Chest ID #154",
            "Gul Mountains Chest ID #155",
            "Gul Mountains Chest ID #156",
            "Gul Mountains Chest ID #157",
            "Gul Mountains Chest ID #158",
            "Gul Mountains Chest ID #159",
            "Gul Mountains Chest ID #160",
            "Gul Mountains Chest ID #163",
            "Gul Mountains Chest ID #164",
            "Gul Mountains Chest ID #165",
            "Gul Mountains Chest ID #166",
            "Gul Mountains Chest ID #167",
            "Gul Mountains Chest ID #168",
            "Gul Mountains Chest ID #169",
            "Gul Mountains Chest ID #171",
            "Gul Mountains Chest ID #172",
        ]))
        map_mural_valley_west.add_locations(get_location_names_with_ids([
            "Mural Valley - West Chest ID #174",
            "Mural Valley - West Chest ID #175",
            "Mural Valley - West Chest ID #176",
            "Mural Valley - West Chest ID #177",
            "Mural Valley - West Chest ID #178",
            "Mural Valley - West Chest ID #179",
            "Mural Valley - West Chest ID #180",
            "Mural Valley - West Chest ID #181",
            "Mural Valley - West Chest ID #182",
            "Mural Valley - West Chest ID #183",
            "Mural Valley - West Chest ID #184",
            "Mural Valley - West Chest ID #185",
            "Mural Valley - West Chest ID #186",
            "Mural Valley - West Chest ID #187",
            "Mural Valley - West Chest ID #188",
            "Mural Valley - West Chest ID #189",
            "Mural Valley - West Chest ID #190",
            "Mural Valley - West Chest ID #194",
        ]))
        map_mural_valley_east.add_locations(get_location_names_with_ids([
            "Mural Valley - East Chest ID #200",
            "Mural Valley - East Chest ID #201",
            "Mural Valley - East Chest ID #202",
            "Mural Valley - East Chest ID #203",
            "Mural Valley - East Chest ID #204",
            "Mural Valley - East Chest ID #205",
            "Mural Valley - East Chest ID #206",
            "Mural Valley - East Chest ID #207",
            "Mural Valley - East Chest ID #208",
            "Mural Valley - East Chest ID #209",
            "Mural Valley - East Chest ID #210",
            "Mural Valley - East Chest ID #211",
            "Mural Valley - East Chest ID #212",
            "Mural Valley - East Chest ID #213",
            "Mural Valley - East Chest ID #214",
            "Mural Valley - East Chest ID #215",
            "Mural Valley - East Chest ID #216",
            "Mural Valley - East Chest ID #217",
            "Mural Valley - East Chest ID #218",
            "Mural Valley - East Chest ID #219",
            "Mural Valley - East Chest ID #221",
            "Mural Valley - East Chest ID #227",
        ]))
        map_road_to_jibral.add_locations(get_location_names_with_ids([
            "Road to Jibral Chest ID #233",
            "Road to Jibral Chest ID #234",
        ]))
        map_flying_fortress_1f.add_locations(get_location_names_with_ids([
            "Flying Fortress - 1F Chest ID #235",
            "Flying Fortress - 1F Chest ID #237",
            "Flying Fortress - 1F Chest ID #240",
        ]))
        map_flying_fortress_2f.add_locations(get_location_names_with_ids([
            "Flying Fortress - 2F Chest ID #241",
            "Flying Fortress - 2F Chest ID #242",
            "Flying Fortress - 2F Chest ID #243",
            "Flying Fortress - 2F Chest ID #244",
            "Flying Fortress - 2F Chest ID #245",
            "Flying Fortress - 2F Chest ID #246",
            "Flying Fortress - 2F Chest ID #247",
            "Flying Fortress - 2F Chest ID #248",
            "Flying Fortress - 2F Chest ID #249",
            "Flying Fortress - 2F Chest ID #250",
            "Flying Fortress - 2F Chest ID #251",
            "Flying Fortress - 2F Chest ID #252",
            "Flying Fortress - 2F Chest ID #253",
            "Flying Fortress - 2F Chest ID #256",
        ]))
        map_laser_field.add_locations(get_location_names_with_ids([
            "Laser Field Chest ID #257",
            "Laser Field Chest ID #258",
            "Laser Field Chest ID #259",
            "Laser Field Chest ID #260",
            "Laser Field Chest ID #261",
            "Laser Field Chest ID #262",
            "Laser Field Chest ID #263",
            "Laser Field Chest ID #264",
            "Laser Field Chest ID #265",
            "Laser Field Chest ID #266",
            "Laser Field Chest ID #267",
            "Laser Field Chest ID #268",
            "Laser Field Chest ID #269",
            "Laser Field Chest ID #270",
            "Laser Field Chest ID #271",
            "Laser Field Chest ID #272",
            "Laser Field Chest ID #273",
            "Laser Field Chest ID #275",
            "Laser Field Chest ID #276",
            "Laser Field Chest ID #277",
        ]))
        map_underground_river.add_locations(get_location_names_with_ids([
            "Underground River Chest ID #278",
            "Underground River Chest ID #279",
            "Underground River Chest ID #280",
            "Underground River Chest ID #281",
            "Underground River Chest ID #282",
            "Underground River Chest ID #283",
            "Underground River Chest ID #284",
            "Underground River Chest ID #285",
            "Underground River Chest ID #286",
            "Underground River Chest ID #287",
        ]))
        map_ancient_factory.add_locations(get_location_names_with_ids([
            "Ancient Factory Chest ID #1104",
            "Ancient Factory Chest ID #288",
            "Ancient Factory Chest ID #289",
            "Ancient Factory Chest ID #290",
            "Ancient Factory Chest ID #291",
            "Ancient Factory Chest ID #292",
            "Ancient Factory Chest ID #293",
            "Ancient Factory Chest ID #294",
            "Ancient Factory Chest ID #296",
            "Ancient Factory Chest ID #298",
            "Ancient Factory Chest ID #299",
            "Ancient Factory Chest ID #300",
            "Ancient Factory Chest ID #301",
            "Ancient Factory Chest ID #302",
            "Ancient Factory Chest ID #303",
            "Ancient Factory Chest ID #304",
            "Ancient Factory Chest ID #305",
            "Ancient Factory Chest ID #306",
            "Ancient Factory Chest ID #307",
        ]))
        map_wire_highlands.add_locations(get_location_names_with_ids([
            "Wire Highlands Chest ID #309",
            "Wire Highlands Chest ID #310",
            "Wire Highlands Chest ID #311",
            "Wire Highlands Chest ID #312",
            "Wire Highlands Chest ID #313",
        ]))
        map_ancient_prison_moat.add_locations(get_location_names_with_ids([
            "Ancient Prison - Moat Chest ID #314",
            "Ancient Prison - Moat Chest ID #315",
            "Ancient Prison - Moat Chest ID #316",
            "Ancient Prison - Moat Chest ID #317",
        ]))
        map_pachess_town_underground.add_locations(get_location_names_with_ids([
            "Pachess Town - Underground Chest ID #1088",
            "Pachess Town - Underground Chest ID #323",
            "Pachess Town - Underground Chest ID #324",
            "Pachess Town - Underground Chest ID #326",
        ]))
        map_nenes_fortress_1f_hallway.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 1F Hallway Chest ID #328",
            "Nene's Fortress - 1F Hallway Chest ID #329",
            "Nene's Fortress - 1F Hallway Chest ID #330",
        ]))
        map_nenes_fortress_2f_hallway.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 2F Hallway Chest ID #331",
            "Nene's Fortress - 2F Hallway Chest ID #332",
            "Nene's Fortress - 2F Hallway Chest ID #334",
        ]))
        map_nenes_fortress_3f_hallway.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 3F Hallway Chest ID #335",
            "Nene's Fortress - 3F Hallway Chest ID #337",
        ]))
        map_nenes_fortress_4f_hallway.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 4F Hallway Chest ID #338",
            "Nene's Fortress - 4F Hallway Chest ID #339",
        ]))
        map_nenes_fortress_5f_hallway.add_locations(get_location_names_with_ids([
            "Nene's Fortress - 5F Hallway Chest ID #340",
            "Nene's Fortress - 5F Hallway Chest ID #341",
            "Nene's Fortress - 5F Hallway Chest ID #342",
            "Nene's Fortress - 5F Hallway Chest ID #343",
        ]))
        map_devour_forest.add_locations(get_location_names_with_ids([
            "Devour Forest Chest ID #348",
            "Devour Forest Chest ID #349",
            "Devour Forest Chest ID #351",
            "Devour Forest Chest ID #352",
            "Devour Forest Chest ID #353",
            "Devour Forest Chest ID #354",
            "Devour Forest Chest ID #355",
            "Devour Forest Chest ID #356",
            "Devour Forest Chest ID #357",
            "Devour Forest Chest ID #358",
            "Devour Forest Chest ID #365",
            "Devour Forest Chest ID #367",
            "Devour Forest Chest ID #368",
            "Devour Forest Chest ID #369",
            "Devour Forest Chest ID #371",
            "Devour Forest Chest ID #372",
            "Devour Forest Chest ID #373",
            "Devour Forest Chest ID #374",
            "Devour Forest Chest ID #375",
        ]))
        map_ancient_ruins_forest.add_locations(get_location_names_with_ids([
            "Ancient Ruins - Forest Chest ID #377",
            "Ancient Ruins - Forest Chest ID #378",
            "Ancient Ruins - Forest Chest ID #379",
            "Ancient Ruins - Forest Chest ID #380",
            "Ancient Ruins - Forest Chest ID #381",
            "Ancient Ruins - Forest Chest ID #382",
            "Ancient Ruins - Forest Chest ID #383",
            "Ancient Ruins - Forest Chest ID #384",
            "Ancient Ruins - Forest Chest ID #385",
            "Ancient Ruins - Forest Chest ID #386",
            "Ancient Ruins - Forest Chest ID #387",
            "Ancient Ruins - Forest Chest ID #388",
            "Ancient Ruins - Forest Chest ID #390",
            "Ancient Ruins - Forest Chest ID #391",
            "Ancient Ruins - Forest Chest ID #392",
        ]))
        map_sea_cube_level_1.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 1 Chest ID #393",
            "Sea Cube - Level 1 Chest ID #394",
            "Sea Cube - Level 1 Chest ID #395",
        ]))
        map_sea_cube_level_2.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 2 Chest ID #396",
            "Sea Cube - Level 2 Chest ID #397",
            "Sea Cube - Level 2 Chest ID #398",
            "Sea Cube - Level 2 Chest ID #399",
            "Sea Cube - Level 2 Chest ID #400",
        ]))
        map_dg2503.add_locations(get_location_names_with_ids([
            "dg2503 Chest ID #401",
            "dg2503 Chest ID #402",
            "dg2503 Chest ID #403",
        ]))
        map_sea_cube_level_3.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 3 Chest ID #404",
            "Sea Cube - Level 3 Chest ID #405",
            "Sea Cube - Level 3 Chest ID #406",
            "Sea Cube - Level 3 Chest ID #407",
        ]))
        map_sea_cube_deepest_area.add_locations(get_location_names_with_ids([
            "Sea Cube - Deepest Area Chest ID #408",
            "Sea Cube - Deepest Area Chest ID #409",
            "Sea Cube - Deepest Area Chest ID #411",
            "Sea Cube - Deepest Area Chest ID #412",
            "Sea Cube - Deepest Area Chest ID #413",
            "Sea Cube - Deepest Area Chest ID #414",
        ]))
        map_sea_cube_hall.add_locations(get_location_names_with_ids([
            "Sea Cube - Hall Chest ID #417",
            "Sea Cube - Hall Chest ID #418",
        ]))
        map_mecha_base_1f.add_locations(get_location_names_with_ids([
            "Mecha Base - 1F Chest ID #419",
            "Mecha Base - 1F Chest ID #420",
            "Mecha Base - 1F Chest ID #421",
            "Mecha Base - 1F Chest ID #422",
            "Mecha Base - 1F Chest ID #423",
            "Mecha Base - 1F Chest ID #424",
        ]))
        map_mecha_base_2f.add_locations(get_location_names_with_ids([
            "Mecha Base - 2F Chest ID #425",
            "Mecha Base - 2F Chest ID #426",
            "Mecha Base - 2F Chest ID #427",
            "Mecha Base - 2F Chest ID #428",
        ]))
        map_mecha_base_3f.add_locations(get_location_names_with_ids([
            "Mecha Base - 3F Chest ID #429",
            "Mecha Base - 3F Chest ID #430",
            "Mecha Base - 3F Chest ID #431",
            "Mecha Base - 3F Chest ID #432",
            "Mecha Base - 3F Chest ID #433",
            "Mecha Base - 3F Chest ID #434",
            "Mecha Base - 3F Chest ID #435",
            "Mecha Base - 3F Chest ID #436",
            "Mecha Base - 3F Chest ID #437",
        ]))
        map_mecha_base_4f.add_locations(get_location_names_with_ids([
            "Mecha Base - 4F Chest ID #438",
            "Mecha Base - 4F Chest ID #439",
            "Mecha Base - 4F Chest ID #440",
            "Mecha Base - 4F Chest ID #441",
            "Mecha Base - 4F Chest ID #442",
        ]))
        map_mecha_base_top_floor.add_locations(get_location_names_with_ids([
            "Mecha Base - Top Floor Chest ID #444",
        ]))
        map_upper_mecha_base_1f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 1F Chest ID #445",
            "Upper Mecha Base - 1F Chest ID #446",
        ]))
        map_upper_mecha_base_2f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 2F Chest ID #447",
            "Upper Mecha Base - 2F Chest ID #448",
            "Upper Mecha Base - 2F Chest ID #449",
        ]))
        map_upper_mecha_base_3f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 3F Chest ID #450",
            "Upper Mecha Base - 3F Chest ID #451",
            "Upper Mecha Base - 3F Chest ID #452",
        ]))
        map_upper_mecha_base_4f.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - 4F Chest ID #453",
            "Upper Mecha Base - 4F Chest ID #454",
        ]))
        map_upper_mecha_base_top_floor.add_locations(get_location_names_with_ids([
            "Upper Mecha Base - Top Floor Chest ID #455",
        ]))
        map_primitive_cube.add_locations(get_location_names_with_ids([
            "Primitive Cube Chest ID #456",
        ]))
        map_primitive_cube_level_1.add_locations(get_location_names_with_ids([
            "Primitive Cube - Level 1 Chest ID #457",
            "Primitive Cube - Level 1 Chest ID #458",
            "Primitive Cube - Level 1 Chest ID #459",
            "Primitive Cube - Level 1 Chest ID #460",
            "Primitive Cube - Level 1 Chest ID #461",
            "Primitive Cube - Level 1 Chest ID #462",
            "Primitive Cube - Level 1 Chest ID #463",
            "Primitive Cube - Level 1 Chest ID #464",
            "Primitive Cube - Level 1 Chest ID #465",
            "Primitive Cube - Level 1 Chest ID #466",
            "Primitive Cube - Level 1 Chest ID #467",
            "Primitive Cube - Level 1 Chest ID #468",
            "Primitive Cube - Level 1 Chest ID #469",
            "Primitive Cube - Level 1 Chest ID #470",
            "Primitive Cube - Level 1 Chest ID #471",
            "Primitive Cube - Level 1 Chest ID #472",
            "Primitive Cube - Level 1 Chest ID #473",
            "Primitive Cube - Level 1 Chest ID #474",
            "Primitive Cube - Level 1 Chest ID #475",
            "Primitive Cube - Level 1 Chest ID #476",
            "Primitive Cube - Level 1 Chest ID #477",
            "Primitive Cube - Level 1 Chest ID #478",
            "Primitive Cube - Level 1 Chest ID #479",
            "Primitive Cube - Level 1 Chest ID #480",
            "Primitive Cube - Level 1 Chest ID #481",
            "Primitive Cube - Level 1 Chest ID #482",
            "Primitive Cube - Level 1 Chest ID #483",
            "Primitive Cube - Level 1 Chest ID #491",
            "Primitive Cube - Level 1 Chest ID #492",
            "Primitive Cube - Level 1 Chest ID #493",
        ]))
        map_primitive_cube_level_2.add_locations(get_location_names_with_ids([
            "Primitive Cube - Level 2 Chest ID #484",
            "Primitive Cube - Level 2 Chest ID #485",
            "Primitive Cube - Level 2 Chest ID #486",
            "Primitive Cube - Level 2 Chest ID #487",
            "Primitive Cube - Level 2 Chest ID #488",
            "Primitive Cube - Level 2 Chest ID #489",
            "Primitive Cube - Level 2 Chest ID #490",
            "Primitive Cube - Level 2 Chest ID #535",
            "Primitive Cube - Level 2 Chest ID #536",
        ]))
        map_primitive_cube_cauldron_chamber.add_locations(get_location_names_with_ids([
            "Primitive Cube - Cauldron Chamber Chest ID #494",
            "Primitive Cube - Cauldron Chamber Chest ID #495",
            "Primitive Cube - Cauldron Chamber Chest ID #496",
            "Primitive Cube - Cauldron Chamber Chest ID #497",
        ]))
        map_aurora_ruins.add_locations(get_location_names_with_ids([
            "Aurora Ruins Chest ID #499",
        ]))
        map_treasure_storehouse_1b.add_locations(get_location_names_with_ids([
            "Treasure Storehouse - 1B Chest ID #503",
            "Treasure Storehouse - 1B Chest ID #504",
            "Treasure Storehouse - 1B Chest ID #505",
            "Treasure Storehouse - 1B Chest ID #506",
            "Treasure Storehouse - 1B Chest ID #507",
        ]))
        map_treasure_storehouse_2b.add_locations(get_location_names_with_ids([
            "Treasure Storehouse - 2B Chest ID #520",
            "Treasure Storehouse - 2B Chest ID #521",
            "Treasure Storehouse - 2B Chest ID #522",
            "Treasure Storehouse - 2B Chest ID #523",
        ]))
        map_treasure_storehouse.add_locations(get_location_names_with_ids([
            "Treasure Storehouse Chest ID #525",
            "Treasure Storehouse Chest ID #526",
            "Treasure Storehouse Chest ID #527",
            "Treasure Storehouse Chest ID #528",
            "Treasure Storehouse Chest ID #529",
            "Treasure Storehouse Chest ID #530",
            "Treasure Storehouse Chest ID #531",
        ]))
        map_lago_village_village_chiefs_house_basement.add_locations(get_location_names_with_ids([
            "Lago Village Village Chief's House - Basement Chest ID #577",
        ]))
        map_lago_village_old_mans_house.add_locations(get_location_names_with_ids([
            "Lago Village Old Man's House Chest ID #986",
        ]))
        map_lago_village_plantlovers_house_1f.add_locations(get_location_names_with_ids([
            "Lago Village Plant-Lover's House - 1F Chest ID #985",
            "Lago Village Plant-Lover's House - 1F Chest ID #987",
            "Lago Village Plant-Lover's House - 1F Chest ID #988",
            "Lago Village Plant-Lover's House - 1F Chest ID #989",
        ]))
        map_lago_village_town_hall.add_locations(get_location_names_with_ids([
            "Lago Village Town Hall Chest ID #570",
            "Lago Village Town Hall Chest ID #571",
            "Lago Village Town Hall Chest ID #984",
        ]))
        map_lago_village_marumaros_house_1f.add_locations(get_location_names_with_ids([
            "Lago Village Marumaro's House - 1F Chest ID #990",
            "Lago Village Marumaro's House - 1F Chest ID #991",
        ]))
        map_talta_village_item_shop.add_locations(get_location_names_with_ids([
            "Talta Village Item Shop Chest ID #1000",
            "Talta Village Item Shop Chest ID #585",
            "Talta Village Item Shop Chest ID #998",
            "Talta Village Item Shop Chest ID #999",
        ]))
        map_jibral_castle_town_shady_room.add_locations(get_location_names_with_ids([
            "Jibral Castle Town Shady Room Chest ID #1014",
            "Jibral Castle Town Shady Room Chest ID #1015",
            "Jibral Castle Town Shady Room Chest ID #630",
            "Jibral Castle Town Shady Room Chest ID #631",
            "Jibral Castle Town Shady Room Chest ID #632",
            "Jibral Castle Town Shady Room Chest ID #633",
            "Jibral Castle Town Shady Room Chest ID #634",
        ]))
        map_jibral_castle_town_house_by_the_fountain.add_locations(get_location_names_with_ids([
            "Jibral Castle Town House by the Fountain Chest ID #1016",
            "Jibral Castle Town House by the Fountain Chest ID #1017",
            "Jibral Castle Town House by the Fountain Chest ID #1018",
        ]))
        map_jibral_castle_town_bodyguards_office.add_locations(get_location_names_with_ids([
            "Jibral Castle Town Bodyguard's Office Chest ID #1019",
            "Jibral Castle Town Bodyguard's Office Chest ID #1020",
            "Jibral Castle Town Bodyguard's Office Chest ID #635",
        ]))
        map_jibral_castle_inner_courtyard_inn_2f.add_locations(get_location_names_with_ids([
            "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #1023",
            "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #1024",
            "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #637",
            "Jibral Castle - Inner Courtyard Inn - 2F Chest ID #638",
        ]))
        map_jibral_castle_1f_great_hall_kitchen.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall Kitchen Chest ID #650",
        ]))
        map_jibral_castle_3f_hallway_guest_quarters.add_locations(get_location_names_with_ids([
            "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1002",
            "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1003",
            "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1004",
            "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1005",
            "Jibral Castle - 3F Hallway Guest Quarters Chest ID #1006",
        ]))
        map_jibral_castle_2f_hallway_zolas_quarters.add_locations(get_location_names_with_ids([
            "Jibral Castle - 2F Hallway Zola's Quarters Chest ID #1009",
            "Jibral Castle - 2F Hallway Zola's Quarters Chest ID #1010",
            "Jibral Castle - 2F Hallway Zola's Quarters Chest ID #654",
        ]))
        map_jibral_castle_3f_hallway_kings_quarters.add_locations(get_location_names_with_ids([
            "Jibral Castle - 3F Hallway King's Quarters Chest ID #653",
        ]))
        map_jibral_castle_basement_hallway_soldiers_waiting_quarters.add_locations(get_location_names_with_ids([
            "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #1011",
            "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #1012",
            "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #1013",
            "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #655",
            "Jibral Castle - Basement Hallway Soldiers' Waiting Quarters Chest ID #656",
        ]))
        map_eternal_engine_lab.add_locations(get_location_names_with_ids([
            "Eternal Engine Lab Chest ID #643",
        ]))
        map_jibral_castle_basement_hallway_lounge.add_locations(get_location_names_with_ids([
            "Jibral Castle - Basement Hallway Lounge Chest ID #646",
        ]))
        map_jibral_castle_2f_hallway_blademasters_waiting_quarters.add_locations(get_location_names_with_ids([
            "Jibral Castle - 2F Hallway Blademasters' Waiting Quarters Chest ID #1007",
            "Jibral Castle - 2F Hallway Blademasters' Waiting Quarters Chest ID #1008",
            "Jibral Castle - 2F Hallway Blademasters' Waiting Quarters Chest ID #651",
        ]))
        map_jibral_castle_2f_hallway_minister_of_states_hall.add_locations(get_location_names_with_ids([
            "Jibral Castle - 2F Hallway Minister of State's Hall Chest ID #652",
        ]))
        map_jibral_castle_2f_hallway_senior_ministers_hall.add_locations(get_location_names_with_ids([
            "Jibral Castle - 2F Hallway Senior Minister's Hall Chest ID #649",
        ]))
        map_alumaru_village_surasuras_friends_house.add_locations(get_location_names_with_ids([
            "Alumaru Village Sura-Sura's Friend's House Chest ID #1025",
            "Alumaru Village Sura-Sura's Friend's House Chest ID #1026",
            "Alumaru Village Sura-Sura's Friend's House Chest ID #1027",
            "Alumaru Village Sura-Sura's Friend's House Chest ID #1028",
        ]))
        map_alumaru_village_scholars_house.add_locations(get_location_names_with_ids([
            "Alumaru Village Scholar's House Chest ID #1083",
        ]))
        map_alumaru_village_inn_2f.add_locations(get_location_names_with_ids([
            "Alumaru Village Inn - 2F Chest ID #1084",
            "Alumaru Village Inn - 2F Chest ID #1085",
            "Alumaru Village Inn - 2F Chest ID #1086",
        ]))
        map_baroy_town_waiting_room_1f.add_locations(get_location_names_with_ids([
            "Baroy Town Waiting Room - 1F Chest ID #1029",
            "Baroy Town Waiting Room - 1F Chest ID #1030",
            "Baroy Town Waiting Room - 1F Chest ID #705",
        ]))
        map_baroy_town_waiting_room_2f.add_locations(get_location_names_with_ids([
            "Baroy Town Waiting Room - 2F Chest ID #1031",
        ]))
        map_baroy_town_house_near_temple.add_locations(get_location_names_with_ids([
            "Baroy Town House Near Temple Chest ID #1032",
            "Baroy Town House Near Temple Chest ID #1033",
            "Baroy Town House Near Temple Chest ID #704",
        ]))
        map_baroy_town_house_by_general_store.add_locations(get_location_names_with_ids([
            "Baroy Town House by General Store Chest ID #1034",
            "Baroy Town House by General Store Chest ID #1035",
            "Baroy Town House by General Store Chest ID #706",
        ]))
        map_baroy_town_rebuilding_garage.add_locations(get_location_names_with_ids([
            "Baroy Town Rebuilding Garage Chest ID #1036",
            "Baroy Town Rebuilding Garage Chest ID #1037",
            "Baroy Town Rebuilding Garage Chest ID #1038",
            "Baroy Town Rebuilding Garage Chest ID #708",
        ]))
        map_baroy_town_inn_2f.add_locations(get_location_names_with_ids([
            "Baroy Town Inn - 2F Chest ID #1039",
            "Baroy Town Inn - 2F Chest ID #1040",
            "Baroy Town Inn - 2F Chest ID #1041",
            "Baroy Town Inn - 2F Chest ID #1042",
        ]))
        map_baroy_town_gate_room_maintenance_room.add_locations(get_location_names_with_ids([
            "Baroy Town - Gate Room Maintenance Room Chest ID #707",
        ]))
        map_baroy_town_gate_room_control_room.add_locations(get_location_names_with_ids([
            "Baroy Town - Gate Room Control Room Chest ID #710",
        ]))
        map_pachess_town_pacifists_house.add_locations(get_location_names_with_ids([
            "Pachess Town Pacifist's House Chest ID #1043",
        ]))
        map_pachess_town_mr_bederays_house.add_locations(get_location_names_with_ids([
            "Pachess Town Mr. Bederay's House Chest ID #1044",
        ]))
        map_pachess_town_large_familys_house.add_locations(get_location_names_with_ids([
            "Pachess Town Large Family's House Chest ID #1045",
            "Pachess Town Large Family's House Chest ID #1046",
        ]))
        map_pachess_town_inn.add_locations(get_location_names_with_ids([
            "Pachess Town Inn Chest ID #1047",
            "Pachess Town Inn Chest ID #1048",
            "Pachess Town Inn Chest ID #1049",
            "Pachess Town Inn Chest ID #1082",
        ]))
        map_pachess_town_elders_house.add_locations(get_location_names_with_ids([
            "Pachess Town Elder's House Chest ID #1050",
            "Pachess Town Elder's House Chest ID #1051",
        ]))
        map_devour_village_old_ladys_house_1f.add_locations(get_location_names_with_ids([
            "Devour Village Old Lady's House - 1F Chest ID #1052",
            "Devour Village Old Lady's House - 1F Chest ID #1053",
        ]))
        map_devour_village_old_ladys_house_2f.add_locations(get_location_names_with_ids([
            "Devour Village Old Lady's House - 2F Chest ID #1054",
            "Devour Village Old Lady's House - 2F Chest ID #1055",
        ]))
        map_devour_village_inn.add_locations(get_location_names_with_ids([
            "Devour Village Inn Chest ID #1056",
            "Devour Village Inn Chest ID #1057",
        ]))
        map_devour_village_private_house.add_locations(get_location_names_with_ids([
            "Devour Village Private House Chest ID #1058",
            "Devour Village Private House Chest ID #1059",
            "Devour Village Private House Chest ID #1060",
            "Devour Village Private House Chest ID #1061",
        ]))
        map_devour_village_private_house_village_outskirts.add_locations(get_location_names_with_ids([
            "Devour Village Private House - Village Outskirts Chest ID #1062",
            "Devour Village Private House - Village Outskirts Chest ID #1063",
            "Devour Village Private House - Village Outskirts Chest ID #1064",
            "Devour Village Private House - Village Outskirts Chest ID #733",
        ]))
        map_noluta_village_old_mans_house.add_locations(get_location_names_with_ids([
            "Noluta Village Old Man's House Chest ID #1065",
            "Noluta Village Old Man's House Chest ID #1066",
            "Noluta Village Old Man's House Chest ID #1067",
            "Noluta Village Old Man's House Chest ID #1068",
        ]))
        map_noluta_village_frados_house.add_locations(get_location_names_with_ids([
            "Noluta Village Frado's House Chest ID #1069",
        ]))
        map_noluta_village_inn.add_locations(get_location_names_with_ids([
            "Noluta Village Inn Chest ID #1070",
        ]))
        map_kelaso_village_underground_feenus_house.add_locations(get_location_names_with_ids([
            "Kelaso Village - Underground Feenu's House Chest ID #1074",
            "Kelaso Village - Underground Feenu's House Chest ID #1075",
        ]))
        map_kelaso_village_underground_inn.add_locations(get_location_names_with_ids([
            "Kelaso Village - Underground Inn Chest ID #1076",
            "Kelaso Village - Underground Inn Chest ID #1077",
            "Kelaso Village - Underground Inn Chest ID #1078",
            "Kelaso Village - Underground Inn Chest ID #1079",
            "Kelaso Village - Underground Inn Chest ID #1080",
        ]))
        map_noluta_village_item_shop.add_locations(get_location_names_with_ids([
            "Noluta Village Item Shop Chest ID #1071",
            "Noluta Village Item Shop Chest ID #750",
        ]))
        map_noluta_village_spell_and_accessory_shop.add_locations(get_location_names_with_ids([
            "Noluta Village Spell and Accessory Shop Chest ID #1072",
            "Noluta Village Spell and Accessory Shop Chest ID #1073",
        ]))
        map_pachess_town_big_familys_house.add_locations(get_location_names_with_ids([
            "Pachess Town Big Family's House Chest ID #1045",
            "Pachess Town Big Family's House Chest ID #1046",
        ]))
        map_jibral_castle_inner_courtyard_inn_1f.add_locations(get_location_names_with_ids([
            "Jibral Castle - Inner Courtyard Inn - 1F Chest ID #1021",
            "Jibral Castle - Inner Courtyard Inn - 1F Chest ID #1022",
            "Jibral Castle - Inner Courtyard Inn - 1F Chest ID #636",
        ]))
        map_talta_village_private_house.add_locations(get_location_names_with_ids([
            "Talta Village Private House Chest ID #992",
        ]))
        map_talta_village_shus_house.add_locations(get_location_names_with_ids([
            "Talta Village Shu's House Chest ID #993",
            "Talta Village Shu's House Chest ID #994",
        ]))
        map_talta_village_fushiras_workshop.add_locations(get_location_names_with_ids([
            "Talta Village Fushira's Workshop Chest ID #597",
        ]))
        map_talta_village_jiros_house_1f.add_locations(get_location_names_with_ids([
            "Talta Village Jiro's House - 1F Chest ID #587",
            "Talta Village Jiro's House - 1F Chest ID #995",
        ]))
        map_talta_village_jiros_house_2f.add_locations(get_location_names_with_ids([
            "Talta Village Jiro's House - 2F Chest ID #996",
        ]))
        map_talta_village_klukes_house_1f.add_locations(get_location_names_with_ids([
            "Talta Village Kluke's House - 1F Chest ID #589",
        ]))
        map_talta_village_inn.add_locations(get_location_names_with_ids([
            "Talta Village Inn Chest ID #1000",
            "Talta Village Inn Chest ID #585",
            "Talta Village Inn Chest ID #998",
            "Talta Village Inn Chest ID #999",
        ]))
        map_sheep_tribe_camp_wilderness.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Wilderness Chest ID #559",
            "Sheep Tribe Camp - Wilderness Chest ID #560",
            "Sheep Tribe Camp - Wilderness Chest ID #561",
            "Sheep Tribe Camp - Wilderness Chest ID #562",
            "Sheep Tribe Camp - Wilderness Chest ID #563",
        ]))
        map_lago_village.add_locations(get_location_names_with_ids([
            "Lago Village Chest ID #566",
            "Lago Village Chest ID #567",
            "Lago Village Chest ID #568",
            "Lago Village Chest ID #569",
            "Lago Village Chest ID #570",
            "Lago Village Chest ID #579",
            "Lago Village Chest ID #580",
            "Lago Village Chest ID #581",
        ]))
        map_sheep_tribe_camp_forest.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Forest Chest ID #572",
            "Sheep Tribe Camp - Forest Chest ID #573",
            "Sheep Tribe Camp - Forest Chest ID #574",
            "Sheep Tribe Camp - Forest Chest ID #575",
        ]))
        map_talta_village.add_locations(get_location_names_with_ids([
            "Talta Village Chest ID #585",
            "Talta Village Chest ID #586",
            "Talta Village Chest ID #591",
            "Talta Village Chest ID #592",
            "Talta Village Chest ID #593",
            "Talta Village Chest ID #594",
            "Talta Village Chest ID #595",
            "Talta Village Chest ID #596",
        ]))
        map_mechat_crash_site.add_locations(get_location_names_with_ids([
            "Mechat Crash Site Chest ID #551",
            "Mechat Crash Site Chest ID #552",
            "Mechat Crash Site Chest ID #553",
            "Mechat Crash Site Chest ID #554",
            "Mechat Crash Site Chest ID #982",
        ]))
        map_mural_town.add_locations(get_location_names_with_ids([
            "Mural Town Chest ID #598",
            "Mural Town Chest ID #603",
            "Mural Town Chest ID #604",
            "Mural Town Chest ID #605",
            "Mural Town Chest ID #606",
            "Mural Town Chest ID #607",
            "Mural Town Chest ID #608",
        ]))
        map_talta_village_camp.add_locations(get_location_names_with_ids([
            "Talta Village Camp Chest ID #609",
            "Talta Village Camp Chest ID #611",
            "Talta Village Camp Chest ID #612",
            "Talta Village Camp Chest ID #613",
        ]))
        map_jibral_castle_town.add_locations(get_location_names_with_ids([
            "Jibral Castle Town Chest ID #627",
            "Jibral Castle Town Chest ID #628",
        ]))
        map_jibral_castle_town_castle_gate.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Castle Gate Chest ID #625",
            "Jibral Castle Town - Castle Gate Chest ID #629",
        ]))
        map_jibral_castle_basement_hallway.add_locations(get_location_names_with_ids([
            "Jibral Castle - Basement Hallway Chest ID #639",
            "Jibral Castle - Basement Hallway Chest ID #640",
            "Jibral Castle - Basement Hallway Chest ID #647",
            "Jibral Castle - Basement Hallway Chest ID #648",
        ]))
        map_jibral_castle_inner_courtyard.add_locations(get_location_names_with_ids([
            "Jibral Castle - Inner Courtyard Chest ID #644",
            "Jibral Castle - Inner Courtyard Chest ID #645",
        ]))
        map_alumaru_village.add_locations(get_location_names_with_ids([
            "Alumaru Village Chest ID #689",
            "Alumaru Village Chest ID #690",
            "Alumaru Village Chest ID #691",
            "Alumaru Village Chest ID #692",
            "Alumaru Village Chest ID #693",
            "Alumaru Village Chest ID #694",
        ]))
        map_baroy_town.add_locations(get_location_names_with_ids([
            "Baroy Town Chest ID #709",
        ]))
        map_baroy_town_temple_basement.add_locations(get_location_names_with_ids([
            "Baroy Town - Temple Basement Chest ID #702",
            "Baroy Town - Temple Basement Chest ID #703",
        ]))
        map_pachess_town.add_locations(get_location_names_with_ids([
            "Pachess Town Chest ID #714",
            "Pachess Town Chest ID #715",
            "Pachess Town Chest ID #716",
            "Pachess Town Chest ID #717",
            "Pachess Town Chest ID #719",
            "Pachess Town Chest ID #720",
            "Pachess Town Chest ID #721",
            "Pachess Town Chest ID #722",
            "Pachess Town Chest ID #723",
            "Pachess Town Chest ID #724",
        ]))
        map_devour_village.add_locations(get_location_names_with_ids([
            "Devour Village Chest ID #731",
            "Devour Village Chest ID #732",
        ]))
        map_noluta_village.add_locations(get_location_names_with_ids([
            "Noluta Village Chest ID #748",
            "Noluta Village Chest ID #749",
            "Noluta Village Chest ID #751",
        ]))
        map_kelaso_village.add_locations(get_location_names_with_ids([
            "Kelaso Village Chest ID #766",
            "Kelaso Village Chest ID #767",
        ]))
        map_kelaso_village_underground.add_locations(get_location_names_with_ids([
            "Kelaso Village - Underground Chest ID #1099",
            "Kelaso Village - Underground Chest ID #764",
            "Kelaso Village - Underground Chest ID #765",
        ]))
        map_mecha_robo_cube.add_locations(get_location_names_with_ids([
            "Mecha Robo Cube Chest ID #777",
            "Mecha Robo Cube Chest ID #778",
            "Mecha Robo Cube Chest ID #779",
            "Mecha Robo Cube Chest ID #780",
        ]))
        map_mountain_cube.add_locations(get_location_names_with_ids([
            "Mountain Cube Chest ID #781",
        ]))
        map_sheep_tribe_camp_lal_mountains.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Lal Mountains Chest ID #755",
            "Sheep Tribe Camp - Lal Mountains Chest ID #756",
            "Sheep Tribe Camp - Lal Mountains Chest ID #757",
            "Sheep Tribe Camp - Lal Mountains Chest ID #758",
            "Sheep Tribe Camp - Lal Mountains Chest ID #759",
            "Sheep Tribe Camp - Lal Mountains Chest ID #760",
        ]))
        map_jibral_castle_town_bell_tower.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower Chest ID #626",
        ]))
        map_jibral_castle_1f_great_hall.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall Chest ID #682",
        ]))
        map_world_southern_giant_ice_fields.add_locations(get_location_names_with_ids([
            "World Map - World - Southern Giant Ice Fields Chest ID #930",
            "World Map - World - Southern Giant Ice Fields Chest ID #931",
            "World Map - World - Southern Giant Ice Fields Chest ID #932",
            "World Map - World - Southern Giant Ice Fields Chest ID #933",
            "World Map - World - Southern Giant Ice Fields Chest ID #934",
            "World Map - World - Southern Giant Ice Fields Chest ID #935",
            "World Map - World - Southern Giant Ice Fields Chest ID #936",
            "World Map - World - Southern Giant Ice Fields Chest ID #937",
            "World Map - World - Southern Giant Ice Fields Chest ID #938",
            "World Map - World - Southern Giant Ice Fields Chest ID #939",
            "World Map - World - Southern Giant Ice Fields Chest ID #940",
            "World Map - World - Southern Giant Ice Fields Chest ID #941",
        ]))
        map_world_near_alumaru_village.add_locations(get_location_names_with_ids([
            "World Map - World - Near Alumaru Village Chest ID #897",
        ]))
        map_world_near_mechat_crash_site.add_locations(get_location_names_with_ids([
            "World Map - World - Near Mechat Crash Site Chest ID #850",
            "World Map - World - Near Mechat Crash Site Chest ID #851",
            "World Map - World - Near Mechat Crash Site Chest ID #852",
        ]))
        map_world_western_jibral_plains.add_locations(get_location_names_with_ids([
            "World Map - World - Western Jibral Plains Chest ID #883",
            "World Map - World - Western Jibral Plains Chest ID #884",
            "World Map - World - Western Jibral Plains Chest ID #885",
            "World Map - World - Western Jibral Plains Chest ID #886",
        ]))
        map_world_gul_mountains.add_locations(get_location_names_with_ids([
            "World Map - World - Gul Mountains Chest ID #876",
            "World Map - World - Gul Mountains Chest ID #877",
        ]))
        map_world_northern_lal_mountains.add_locations(get_location_names_with_ids([
            "World Map - World - Northern Lal Mountains Chest ID #958",
            "World Map - World - Northern Lal Mountains Chest ID #959",
        ]))
        map_world_coastal_road.add_locations(get_location_names_with_ids([
            "World Map - World - Coastal Road Chest ID #879",
            "World Map - World - Coastal Road Chest ID #881",
        ]))
        map_world_near_devour_village.add_locations(get_location_names_with_ids([
            "World Map - World - Near Devour Village Chest ID #944",
        ]))
        map_world_eastern_deserted_island.add_locations(get_location_names_with_ids([
            "World Map - World - Eastern Deserted Island Chest ID #973",
            "World Map - World - Eastern Deserted Island Chest ID #974",
        ]))
        map_world_near_exile_forest.add_locations(get_location_names_with_ids([
            "World Map - World - Near Exile Forest Chest ID #891",
            "World Map - World - Near Exile Forest Chest ID #892",
            "World Map - World - Near Exile Forest Chest ID #895",
            "World Map - World - Near Exile Forest Chest ID #896",
        ]))
        map_world_near_talta_village.add_locations(get_location_names_with_ids([
            "World Map - World - Near Talta Village Chest ID #878",
            "World Map - World - Near Talta Village Chest ID #880",
        ]))
        map_world_wire_highlands.add_locations(get_location_names_with_ids([
            "World Map - World - Wire Highlands Chest ID #903",
            "World Map - World - Wire Highlands Chest ID #904",
            "World Map - World - Wire Highlands Chest ID #905",
        ]))
        map_world_northern_giant_ice_fields.add_locations(get_location_names_with_ids([
            "World Map - World - Northern Giant Ice Fields Chest ID #921",
            "World Map - World - Northern Giant Ice Fields Chest ID #922",
            "World Map - World - Northern Giant Ice Fields Chest ID #923",
            "World Map - World - Northern Giant Ice Fields Chest ID #924",
            "World Map - World - Northern Giant Ice Fields Chest ID #925",
            "World Map - World - Northern Giant Ice Fields Chest ID #926",
            "World Map - World - Northern Giant Ice Fields Chest ID #927",
            "World Map - World - Northern Giant Ice Fields Chest ID #928",
            "World Map - World - Northern Giant Ice Fields Chest ID #929",
        ]))
        map_world_lago_village_south.add_locations(get_location_names_with_ids([
            "World Map - World - Lago Village - South Chest ID #863",
        ]))
        map_world_northern_jibral_plains.add_locations(get_location_names_with_ids([
            "World Map - World - Northern Jibral Plains Chest ID #882",
        ]))
        map_world_near_kelaso_village.add_locations(get_location_names_with_ids([
            "World Map - World - Near Kelaso Village Chest ID #979",
            "World Map - World - Near Kelaso Village Chest ID #980",
            "World Map - World - Near Kelaso Village Chest ID #981",
        ]))
        map_world_gul_highlands.add_locations(get_location_names_with_ids([
            "World Map - World - Gul Highlands Chest ID #870",
            "World Map - World - Gul Highlands Chest ID #871",
            "World Map - World - Gul Highlands Chest ID #872",
            "World Map - World - Gul Highlands Chest ID #873",
            "World Map - World - Gul Highlands Chest ID #874",
            "World Map - World - Gul Highlands Chest ID #875",
        ]))
        map_world_island_of_the_dead.add_locations(get_location_names_with_ids([
            "World Map - World - Island of the Dead Chest ID #869",
        ]))
        map_world_near_slender_rock.add_locations(get_location_names_with_ids([
            "World Map - World - Near Slender Rock Chest ID #919",
        ]))
        map_world_eastern_jibral_plains.add_locations(get_location_names_with_ids([
            "World Map - World - Eastern Jibral Plains Chest ID #887",
            "World Map - World - Eastern Jibral Plains Chest ID #888",
            "World Map - World - Eastern Jibral Plains Chest ID #890",
        ]))
        map_world_giant_snow_fields.add_locations(get_location_names_with_ids([
            "World Map - World - Giant Snow Fields Chest ID #945",
            "World Map - World - Giant Snow Fields Chest ID #946",
            "World Map - World - Giant Snow Fields Chest ID #947",
            "World Map - World - Giant Snow Fields Chest ID #948",
            "World Map - World - Giant Snow Fields Chest ID #949",
            "World Map - World - Giant Snow Fields Chest ID #950",
            "World Map - World - Giant Snow Fields Chest ID #951",
            "World Map - World - Giant Snow Fields Chest ID #952",
        ]))
        map_world_jibral_highlands.add_locations(get_location_names_with_ids([
            "World Map - World - Jibral Highlands Chest ID #898",
            "World Map - World - Jibral Highlands Chest ID #899",
            "World Map - World - Jibral Highlands Chest ID #900",
            "World Map - World - Jibral Highlands Chest ID #901",
            "World Map - World - Jibral Highlands Chest ID #902",
        ]))
        map_world_eastern_lot_wilderness.add_locations(get_location_names_with_ids([
            "World Map - World - Eastern Lot Wilderness Chest ID #853",
            "World Map - World - Eastern Lot Wilderness Chest ID #854",
            "World Map - World - Eastern Lot Wilderness Chest ID #855",
            "World Map - World - Eastern Lot Wilderness Chest ID #856",
        ]))
        map_world_southwestern_deserted_island.add_locations(get_location_names_with_ids([
            "World Map - World - Southwestern Deserted Island Chest ID #975",
        ]))
        map_world_western_deserted_island.add_locations(get_location_names_with_ids([
            "World Map - World - Western Deserted Island Chest ID #977",
            "World Map - World - Western Deserted Island Chest ID #978",
        ]))
        map_world_canyon_east.add_locations(get_location_names_with_ids([
            "World Map - World - Canyon - East Chest ID #906",
            "World Map - World - Canyon - East Chest ID #907",
            "World Map - World - Canyon - East Chest ID #908",
            "World Map - World - Canyon - East Chest ID #909",
            "World Map - World - Canyon - East Chest ID #910",
            "World Map - World - Canyon - East Chest ID #911",
            "World Map - World - Canyon - East Chest ID #912",
            "World Map - World - Canyon - East Chest ID #913",
        ]))
        map_world_southern_lal_mountains.add_locations(get_location_names_with_ids([
            "World Map - World - Southern Lal Mountains Chest ID #961",
            "World Map - World - Southern Lal Mountains Chest ID #962",
            "World Map - World - Southern Lal Mountains Chest ID #963",
            "World Map - World - Southern Lal Mountains Chest ID #964",
        ]))
        map_world_exile_forest_north.add_locations(get_location_names_with_ids([
            "World Map - World - Exile Forest - North Chest ID #893",
            "World Map - World - Exile Forest - North Chest ID #894",
        ]))
        map_world_noluta_village_west.add_locations(get_location_names_with_ids([
            "World Map - World - Noluta Village - West Chest ID #953",
            "World Map - World - Noluta Village - West Chest ID #954",
            "World Map - World - Noluta Village - West Chest ID #955",
            "World Map - World - Noluta Village - West Chest ID #956",
            "World Map - World - Noluta Village - West Chest ID #957",
        ]))
        map_world_pachess_plateau.add_locations(get_location_names_with_ids([
            "World Map - World - Pachess Plateau Chest ID #914",
            "World Map - World - Pachess Plateau Chest ID #917",
            "World Map - World - Pachess Plateau Chest ID #918",
        ]))
        map_world_southern_deserted_island.add_locations(get_location_names_with_ids([
            "World Map - World - Southern Deserted Island Chest ID #976",
        ]))
        map_world_western_lot_wilderness.add_locations(get_location_names_with_ids([
            "World Map - World - Western Lot Wilderness Chest ID #857",
            "World Map - World - Western Lot Wilderness Chest ID #858",
            "World Map - World - Western Lot Wilderness Chest ID #859",
            "World Map - World - Western Lot Wilderness Chest ID #860",
            "World Map - World - Western Lot Wilderness Chest ID #861",
            "World Map - World - Western Lot Wilderness Chest ID #862",
        ]))
        map_world_near_jibral_castle.add_locations(get_location_names_with_ids([
            "World Map - World - Near Jibral Castle Chest ID #889",
        ]))
        map_world_lal_highlands.add_locations(get_location_names_with_ids([
            "World Map - World - Lal Highlands Chest ID #960",
        ]))
        map_world_canyon_west.add_locations(get_location_names_with_ids([
            "World Map - World - Canyon - West Chest ID #920",
            "World Map - World - Canyon - West Chest ID #942",
            "World Map - World - Canyon - West Chest ID #943",
        ]))
        map_world_near_pachess_town.add_locations(get_location_names_with_ids([
            "World Map - World - Near Pachess Town Chest ID #915",
            "World Map - World - Near Pachess Town Chest ID #916",
        ]))
        map_world_wetlands.add_locations(get_location_names_with_ids([
            "World Map - World - Wetlands Chest ID #864",
            "World Map - World - Wetlands Chest ID #865",
            "World Map - World - Wetlands Chest ID #866",
            "World Map - World - Wetlands Chest ID #867",
            "World Map - World - Wetlands Chest ID #868",
        ]))
        map_world_great_desert.add_locations(get_location_names_with_ids([
            "World Map - World - Great Desert Chest ID #965",
            "World Map - World - Great Desert Chest ID #966",
            "World Map - World - Great Desert Chest ID #967",
            "World Map - World - Great Desert Chest ID #968",
            "World Map - World - Great Desert Chest ID #969",
            "World Map - World - Great Desert Chest ID #970",
            "World Map - World - Great Desert Chest ID #971",
            "World Map - World - Great Desert Chest ID #972",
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
            "Defeat Winking Patroller Boss Reward 23",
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
        class_sword_master = world.get_region("Class Sword Master")
        class_generalist = world.get_region("Class Generalist")
        class_assassin = world.get_region("Class Assassin")
        class_black_magic = world.get_region("Class Black Magic")
        class_guardian = world.get_region("Class Guardian")
        class_monk = world.get_region("Class Monk")
        class_white_magic = world.get_region("Class White Magic")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_support_magic = world.get_region("Class Support Magic")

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
        class_sword_master = world.get_region("Class Sword Master")
        class_generalist = world.get_region("Class Generalist")
        class_assassin = world.get_region("Class Assassin")
        class_black_magic = world.get_region("Class Black Magic")
        class_guardian = world.get_region("Class Guardian")
        class_monk = world.get_region("Class Monk")
        class_white_magic = world.get_region("Class White Magic")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_support_magic = world.get_region("Class Support Magic")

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
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")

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
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")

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