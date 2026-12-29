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
    "Alumaru Village Chest ID #688" : 0,
    "Alumaru Village Chest ID #689" : 1,
    "Alumaru Village Chest ID #690" : 2,
    "Alumaru Village Chest ID #691" : 3,
    "Alumaru Village Chest ID #692" : 4,
    "Alumaru Village Chest ID #693" : 5,
    "Alumaru Village Chest ID #694" : 6,
    "Alumaru Village Chest ID #695" : 7,
    # Ancient Factory
    "Ancient Factory Chest ID #1104" : 8,
    "Ancient Factory Chest ID #288" : 9,
    "Ancient Factory Chest ID #289" : 10,
    "Ancient Factory Chest ID #290" : 11,
    "Ancient Factory Chest ID #291" : 12,
    "Ancient Factory Chest ID #292" : 13,
    "Ancient Factory Chest ID #293" : 14,
    "Ancient Factory Chest ID #294" : 15,
    "Ancient Factory Chest ID #296" : 16,
    "Ancient Factory Chest ID #298" : 17,
    "Ancient Factory Chest ID #299" : 18,
    "Ancient Factory Chest ID #300" : 19,
    "Ancient Factory Chest ID #301" : 20,
    "Ancient Factory Chest ID #302" : 21,
    "Ancient Factory Chest ID #303" : 22,
    "Ancient Factory Chest ID #304" : 23,
    "Ancient Factory Chest ID #305" : 24,
    "Ancient Factory Chest ID #306" : 25,
    "Ancient Factory Chest ID #307" : 26,
    # Ancient Hospital Ruins - 1F
    "Ancient Hospital Ruins - 1F Chest ID #54" : 27,
    "Ancient Hospital Ruins - 1F Chest ID #55" : 28,
    "Ancient Hospital Ruins - 1F Chest ID #56" : 29,
    "Ancient Hospital Ruins - 1F Chest ID #58" : 30,
    "Ancient Hospital Ruins - 1F Chest ID #59" : 31,
    "Ancient Hospital Ruins - 1F Chest ID #60" : 32,
    "Ancient Hospital Ruins - 1F Chest ID #61" : 33,
    "Ancient Hospital Ruins - 1F Chest ID #62" : 34,
    # Ancient Hospital Ruins - 2F
    "Ancient Hospital Ruins - 2F Chest ID #63" : 35,
    "Ancient Hospital Ruins - 2F Chest ID #64" : 36,
    "Ancient Hospital Ruins - 2F Chest ID #65" : 37,
    "Ancient Hospital Ruins - 2F Chest ID #66" : 38,
    "Ancient Hospital Ruins - 2F Chest ID #67" : 39,
    "Ancient Hospital Ruins - 2F Chest ID #68" : 40,
    "Ancient Hospital Ruins - 2F Chest ID #70" : 41,
    "Ancient Hospital Ruins - 2F Chest ID #71" : 42,
    "Ancient Hospital Ruins - 2F Chest ID #73" : 43,
    "Ancient Hospital Ruins - 2F Chest ID #74" : 44,
    # Ancient Hospital Ruins - 3F
    "Ancient Hospital Ruins - 3F Chest ID #78" : 45,
    "Ancient Hospital Ruins - 3F Chest ID #79" : 46,
    "Ancient Hospital Ruins - 3F Chest ID #80" : 47,
    "Ancient Hospital Ruins - 3F Chest ID #81" : 48,
    "Ancient Hospital Ruins - 3F Chest ID #82" : 49,
    "Ancient Hospital Ruins - 3F Chest ID #83" : 50,
    "Ancient Hospital Ruins - 3F Chest ID #84" : 51,
    "Ancient Hospital Ruins - 3F Chest ID #85" : 52,
    "Ancient Hospital Ruins - 3F Chest ID #86" : 53,
    "Ancient Hospital Ruins - 3F Chest ID #87" : 54,
    "Ancient Hospital Ruins - 3F Chest ID #983" : 55,
    # Ancient Hospital Ruins - Entrance
    "Ancient Hospital Ruins - Entrance Chest ID #95" : 56,
    "Ancient Hospital Ruins - Entrance Chest ID #96" : 57,
    # Ancient Hospital Ruins - Hall
    "Ancient Hospital Ruins - Hall Chest ID #88" : 58,
    "Ancient Hospital Ruins - Hall Chest ID #89" : 59,
    "Ancient Hospital Ruins - Hall Chest ID #90" : 60,
    # Ancient Hospital Ruins - Urn Room
    "Ancient Hospital Ruins - Urn Room Chest ID #92" : 61,
    "Ancient Hospital Ruins - Urn Room Chest ID #93" : 62,
    # Ancient Prison - Moat
    "Ancient Prison - Moat Chest ID #314" : 63,
    "Ancient Prison - Moat Chest ID #315" : 64,
    "Ancient Prison - Moat Chest ID #316" : 65,
    "Ancient Prison - Moat Chest ID #317" : 66,
    # Ancient Ruins - Caverns
    "Ancient Ruins - Caverns Chest ID #1" : 67,
    "Ancient Ruins - Caverns Chest ID #1100" : 68,
    "Ancient Ruins - Caverns Chest ID #1101" : 69,
    "Ancient Ruins - Caverns Chest ID #1102" : 70,
    "Ancient Ruins - Caverns Chest ID #2" : 71,
    "Ancient Ruins - Caverns Chest ID #3" : 72,
    "Ancient Ruins - Caverns Chest ID #5" : 73,
    "Ancient Ruins - Caverns Chest ID #6" : 74,
    "Ancient Ruins - Caverns Chest ID #7" : 75,
    "Ancient Ruins - Caverns Chest ID #8" : 76,
    "Ancient Ruins - Caverns Chest ID #9" : 77,
    # Ancient Ruins - Forest
    "Ancient Ruins - Forest Chest ID #377" : 78,
    "Ancient Ruins - Forest Chest ID #378" : 79,
    "Ancient Ruins - Forest Chest ID #379" : 80,
    "Ancient Ruins - Forest Chest ID #380" : 81,
    "Ancient Ruins - Forest Chest ID #381" : 82,
    "Ancient Ruins - Forest Chest ID #382" : 83,
    "Ancient Ruins - Forest Chest ID #383" : 84,
    "Ancient Ruins - Forest Chest ID #384" : 85,
    "Ancient Ruins - Forest Chest ID #385" : 86,
    "Ancient Ruins - Forest Chest ID #386" : 87,
    "Ancient Ruins - Forest Chest ID #387" : 88,
    "Ancient Ruins - Forest Chest ID #388" : 89,
    "Ancient Ruins - Forest Chest ID #389" : 90,
    "Ancient Ruins - Forest Chest ID #391" : 91,
    "Ancient Ruins - Forest Chest ID #392" : 92,
    # Aurora Ruins
    "Aurora Ruins Chest ID #498" : 93,
    "Aurora Ruins Chest ID #499" : 94,
    # Baroy Town
    "Baroy Town Chest ID #696" : 95,
    "Baroy Town Chest ID #709" : 96,
    # Baroy Town - Gate Room
    "Baroy Town - Gate Room Chest ID #701" : 97,
    # Baroy Town - Temple Basement
    "Baroy Town - Temple Basement Chest ID #702" : 98,
    "Baroy Town - Temple Basement Chest ID #703" : 99,
    # Big Family's House
    "Big Family's House Chest ID #1045" : 100,
    "Big Family's House Chest ID #1046" : 101,
    # Blademasters' Waiting Quarters
    "Blademasters' Waiting Quarters Chest ID #1007" : 102,
    "Blademasters' Waiting Quarters Chest ID #1008" : 103,
    "Blademasters' Waiting Quarters Chest ID #651" : 104,
    # Bodyguard's Office
    "Bodyguard's Office Chest ID #1019" : 105,
    "Bodyguard's Office Chest ID #635" : 106,
    "Bodyguard's Office Chest ID #678" : 107,
    # Cafe Jibral
    "Cafe Jibral Chest ID #1112" : 108,
    "Cafe Jibral Chest ID #665" : 109,
    "Cafe Jibral Chest ID #666" : 110,
    "Cafe Jibral Chest ID #667" : 111,
    # Control Room
    "Control Room Chest ID #710" : 112,
    # Devour Forest
    "Devour Forest Chest ID #348" : 113,
    "Devour Forest Chest ID #349" : 114,
    "Devour Forest Chest ID #351" : 115,
    "Devour Forest Chest ID #352" : 116,
    "Devour Forest Chest ID #353" : 117,
    "Devour Forest Chest ID #354" : 118,
    "Devour Forest Chest ID #355" : 119,
    "Devour Forest Chest ID #356" : 120,
    "Devour Forest Chest ID #357" : 121,
    "Devour Forest Chest ID #358" : 122,
    "Devour Forest Chest ID #365" : 123,
    "Devour Forest Chest ID #367" : 124,
    "Devour Forest Chest ID #368" : 125,
    "Devour Forest Chest ID #369" : 126,
    "Devour Forest Chest ID #371" : 127,
    "Devour Forest Chest ID #372" : 128,
    "Devour Forest Chest ID #373" : 129,
    "Devour Forest Chest ID #374" : 130,
    "Devour Forest Chest ID #375" : 131,
    # Devour Village
    "Devour Village Chest ID #725" : 132,
    "Devour Village Chest ID #726" : 133,
    "Devour Village Chest ID #731" : 134,
    "Devour Village Chest ID #732" : 135,
    # Drill Machine - 1F
    "Drill Machine - 1F Chest ID #42" : 136,
    "Drill Machine - 1F Chest ID #43" : 137,
    "Drill Machine - 1F Chest ID #44" : 138,
    "Drill Machine - 1F Chest ID #45" : 139,
    # Drill Machine - 2F
    "Drill Machine - 2F Chest ID #47" : 140,
    "Drill Machine - 2F Chest ID #48" : 141,
    "Drill Machine - 2F Chest ID #49" : 142,
    "Drill Machine - 2F Chest ID #50" : 143,
    "Drill Machine - 2F Chest ID #51" : 144,
    # Elder's House
    "Elder's House Chest ID #1050" : 145,
    "Elder's House Chest ID #1051" : 146,
    # Eternal Engine Lab
    "Eternal Engine Lab Chest ID #643" : 147,
    # Exile Forest - Caverns
    "Exile Forest - Caverns Chest ID #500" : 148,
    "Exile Forest - Caverns Chest ID #501" : 149,
    "Exile Forest - Caverns Chest ID #502" : 150,
    # Feenu's House
    "Feenu's House Chest ID #1074" : 151,
    "Feenu's House Chest ID #1075" : 152,
    # Flying Fortress
    "Flying Fortress Chest ID #10" : 153,
    "Flying Fortress Chest ID #11" : 154,
    "Flying Fortress Chest ID #12" : 155,
    "Flying Fortress Chest ID #13" : 156,
    "Flying Fortress Chest ID #14" : 157,
    # Flying Fortress - 1F
    "Flying Fortress - 1F Chest ID #235" : 158,
    "Flying Fortress - 1F Chest ID #237" : 159,
    "Flying Fortress - 1F Chest ID #238" : 160,
    "Flying Fortress - 1F Chest ID #240" : 161,
    # Flying Fortress - 2F
    "Flying Fortress - 2F Chest ID #241" : 162,
    "Flying Fortress - 2F Chest ID #242" : 163,
    "Flying Fortress - 2F Chest ID #243" : 164,
    "Flying Fortress - 2F Chest ID #244" : 165,
    "Flying Fortress - 2F Chest ID #245" : 166,
    "Flying Fortress - 2F Chest ID #246" : 167,
    "Flying Fortress - 2F Chest ID #247" : 168,
    "Flying Fortress - 2F Chest ID #249" : 169,
    "Flying Fortress - 2F Chest ID #250" : 170,
    "Flying Fortress - 2F Chest ID #251" : 171,
    "Flying Fortress - 2F Chest ID #252" : 172,
    "Flying Fortress - 2F Chest ID #254" : 173,
    "Flying Fortress - 2F Chest ID #255" : 174,
    "Flying Fortress - 2F Chest ID #256" : 175,
    # Forest of the Dead
    "Forest of the Dead Chest ID #115" : 176,
    "Forest of the Dead Chest ID #118" : 177,
    "Forest of the Dead Chest ID #119" : 178,
    "Forest of the Dead Chest ID #120" : 179,
    "Forest of the Dead Chest ID #121" : 180,
    "Forest of the Dead Chest ID #122" : 181,
    "Forest of the Dead Chest ID #123" : 182,
    "Forest of the Dead Chest ID #124" : 183,
    "Forest of the Dead Chest ID #125" : 184,
    "Forest of the Dead Chest ID #126" : 185,
    "Forest of the Dead Chest ID #127" : 186,
    "Forest of the Dead Chest ID #128" : 187,
    "Forest of the Dead Chest ID #129" : 188,
    "Forest of the Dead Chest ID #130" : 189,
    "Forest of the Dead Chest ID #131" : 190,
    "Forest of the Dead Chest ID #132" : 191,
    "Forest of the Dead Chest ID #134" : 192,
    "Forest of the Dead Chest ID #135" : 193,
    "Forest of the Dead Chest ID #136" : 194,
    "Forest of the Dead Chest ID #138" : 195,
    "Forest of the Dead Chest ID #139" : 196,
    "Forest of the Dead Chest ID #141" : 197,
    "Forest of the Dead Chest ID #143" : 198,
    "Forest of the Dead Chest ID #145" : 199,
    "Forest of the Dead Chest ID #146" : 200,
    # Frado's House
    "Frado's House Chest ID #1069" : 201,
    # Guest Quarters
    "Guest Quarters Chest ID #1002" : 202,
    "Guest Quarters Chest ID #1003" : 203,
    "Guest Quarters Chest ID #1004" : 204,
    "Guest Quarters Chest ID #1005" : 205,
    "Guest Quarters Chest ID #1006" : 206,
    # Gul Mountains
    "Gul Mountains Chest ID #147" : 207,
    "Gul Mountains Chest ID #148" : 208,
    "Gul Mountains Chest ID #149" : 209,
    "Gul Mountains Chest ID #150" : 210,
    "Gul Mountains Chest ID #151" : 211,
    "Gul Mountains Chest ID #153" : 212,
    "Gul Mountains Chest ID #154" : 213,
    "Gul Mountains Chest ID #155" : 214,
    "Gul Mountains Chest ID #156" : 215,
    "Gul Mountains Chest ID #157" : 216,
    "Gul Mountains Chest ID #158" : 217,
    "Gul Mountains Chest ID #159" : 218,
    "Gul Mountains Chest ID #160" : 219,
    "Gul Mountains Chest ID #162" : 220,
    "Gul Mountains Chest ID #163" : 221,
    "Gul Mountains Chest ID #164" : 222,
    "Gul Mountains Chest ID #166" : 223,
    "Gul Mountains Chest ID #167" : 224,
    "Gul Mountains Chest ID #168" : 225,
    "Gul Mountains Chest ID #169" : 226,
    "Gul Mountains Chest ID #171" : 227,
    "Gul Mountains Chest ID #172" : 228,
    "Gul Mountains Chest ID #173" : 229,
    # Head Doctor's Room
    "Head Doctor's Room Chest ID #1089" : 230,
    "Head Doctor's Room Chest ID #1090" : 231,
    "Head Doctor's Room Chest ID #1091" : 232,
    "Head Doctor's Room Chest ID #75" : 233,
    "Head Doctor's Room Chest ID #76" : 234,
    "Head Doctor's Room Chest ID #77" : 235,
    # House Near Temple
    "House Near Temple Chest ID #1032" : 236,
    "House Near Temple Chest ID #1033" : 237,
    "House Near Temple Chest ID #704" : 238,
    # House by General Store
    "House by General Store Chest ID #1034" : 239,
    "House by General Store Chest ID #1035" : 240,
    "House by General Store Chest ID #706" : 241,
    # House by the Fountain
    "House by the Fountain Chest ID #1016" : 242,
    "House by the Fountain Chest ID #1017" : 243,
    "House by the Fountain Chest ID #1018" : 244,
    "House by the Fountain Chest ID #1087" : 245,
    "House by the Fountain Chest ID #672" : 246,
    # Inn
    "Inn Chest ID #1000" : 247,
    "Inn Chest ID #1047" : 248,
    "Inn Chest ID #1048" : 249,
    "Inn Chest ID #1049" : 250,
    "Inn Chest ID #1056" : 251,
    "Inn Chest ID #1057" : 252,
    "Inn Chest ID #1070" : 253,
    "Inn Chest ID #1076" : 254,
    "Inn Chest ID #1077" : 255,
    "Inn Chest ID #1078" : 256,
    "Inn Chest ID #1079" : 257,
    "Inn Chest ID #1080" : 258,
    "Inn Chest ID #1082" : 259,
    "Inn Chest ID #584" : 260,
    "Inn Chest ID #585" : 261,
    "Inn Chest ID #998" : 262,
    "Inn Chest ID #999" : 263,
    # Inn - 1F
    "Inn - 1F Chest ID #1021" : 264,
    "Inn - 1F Chest ID #1022" : 265,
    "Inn - 1F Chest ID #636" : 266,
    # Inn - 2F
    "Inn - 2F Chest ID #1023" : 267,
    "Inn - 2F Chest ID #1024" : 268,
    "Inn - 2F Chest ID #1039" : 269,
    "Inn - 2F Chest ID #1040" : 270,
    "Inn - 2F Chest ID #1041" : 271,
    "Inn - 2F Chest ID #1042" : 272,
    "Inn - 2F Chest ID #1084" : 273,
    "Inn - 2F Chest ID #1085" : 274,
    "Inn - 2F Chest ID #1086" : 275,
    "Inn - 2F Chest ID #637" : 276,
    "Inn - 2F Chest ID #638" : 277,
    "Inn - 2F Chest ID #685" : 278,
    # Item Shop
    "Item Shop Chest ID #1000" : 279,
    "Item Shop Chest ID #1071" : 280,
    "Item Shop Chest ID #585" : 281,
    "Item Shop Chest ID #670" : 282,
    "Item Shop Chest ID #735" : 283,
    "Item Shop Chest ID #750" : 284,
    "Item Shop Chest ID #998" : 285,
    "Item Shop Chest ID #999" : 286,
    # Jibral Castle - 1F Great Hall
    "Jibral Castle - 1F Great Hall Chest ID #1001" : 287,
    "Jibral Castle - 1F Great Hall Chest ID #680" : 288,
    "Jibral Castle - 1F Great Hall Chest ID #681" : 289,
    "Jibral Castle - 1F Great Hall Chest ID #682" : 290,
    # Jibral Castle - Basement Hallway
    "Jibral Castle - Basement Hallway Chest ID #639" : 291,
    "Jibral Castle - Basement Hallway Chest ID #640" : 292,
    "Jibral Castle - Basement Hallway Chest ID #647" : 293,
    "Jibral Castle - Basement Hallway Chest ID #648" : 294,
    # Jibral Castle - Inner Courtyard 
    "Jibral Castle - Inner Courtyard  Chest ID #644" : 295,
    "Jibral Castle - Inner Courtyard  Chest ID #645" : 296,
    # Jibral Castle Town
    "Jibral Castle Town Chest ID #627" : 297,
    "Jibral Castle Town Chest ID #628" : 298,
    "Jibral Castle Town Chest ID #657" : 299,
    "Jibral Castle Town Chest ID #658" : 300,
    "Jibral Castle Town Chest ID #659" : 301,
    "Jibral Castle Town Chest ID #660" : 302,
    "Jibral Castle Town Chest ID #662" : 303,
    "Jibral Castle Town Chest ID #677" : 304,
    # Jibral Castle Town - Bell Tower
    "Jibral Castle Town - Bell Tower Chest ID #626" : 305,
    "Jibral Castle Town - Bell Tower Chest ID #675" : 306,
    # Jibral Castle Town - Castle Gate
    "Jibral Castle Town - Castle Gate Chest ID #625" : 307,
    "Jibral Castle Town - Castle Gate Chest ID #629" : 308,
    # Jiro's House - 1F
    "Jiro's House - 1F Chest ID #587" : 309,
    "Jiro's House - 1F Chest ID #995" : 310,
    # Jiro's House - 2F
    "Jiro's House - 2F Chest ID #996" : 311,
    # Kelaso Lodge
    "Kelaso Lodge Chest ID #768" : 312,
    # Kelaso Village
    "Kelaso Village Chest ID #766" : 313,
    "Kelaso Village Chest ID #767" : 314,
    # Kelaso Village - Underground
    "Kelaso Village - Underground Chest ID #1099" : 315,
    "Kelaso Village - Underground Chest ID #764" : 316,
    "Kelaso Village - Underground Chest ID #765" : 317,
    # King's Quarters
    "King's Quarters Chest ID #653" : 318,
    # Kitchen
    "Kitchen Chest ID #650" : 319,
    # Kluke's House - 1F
    "Kluke's House - 1F Chest ID #589" : 320,
    # Lago Village
    "Lago Village Chest ID #566" : 321,
    "Lago Village Chest ID #567" : 322,
    "Lago Village Chest ID #568" : 323,
    "Lago Village Chest ID #569" : 324,
    "Lago Village Chest ID #570" : 325,
    "Lago Village Chest ID #579" : 326,
    "Lago Village Chest ID #580" : 327,
    "Lago Village Chest ID #581" : 328,
    "Lago Village Chest ID #582" : 329,
    # Large Family's House
    "Large Family's House Chest ID #1045" : 330,
    "Large Family's House Chest ID #1046" : 331,
    # Laser Field
    "Laser Field Chest ID #257" : 332,
    "Laser Field Chest ID #258" : 333,
    "Laser Field Chest ID #259" : 334,
    "Laser Field Chest ID #260" : 335,
    "Laser Field Chest ID #261" : 336,
    "Laser Field Chest ID #262" : 337,
    "Laser Field Chest ID #263" : 338,
    "Laser Field Chest ID #264" : 339,
    "Laser Field Chest ID #265" : 340,
    "Laser Field Chest ID #266" : 341,
    "Laser Field Chest ID #267" : 342,
    "Laser Field Chest ID #268" : 343,
    "Laser Field Chest ID #269" : 344,
    "Laser Field Chest ID #270" : 345,
    "Laser Field Chest ID #271" : 346,
    "Laser Field Chest ID #272" : 347,
    "Laser Field Chest ID #273" : 348,
    "Laser Field Chest ID #274" : 349,
    "Laser Field Chest ID #276" : 350,
    "Laser Field Chest ID #277" : 351,
    # Lot Wilderness - East
    "Lot Wilderness - East Chest ID #16" : 352,
    "Lot Wilderness - East Chest ID #19" : 353,
    "Lot Wilderness - East Chest ID #20" : 354,
    "Lot Wilderness - East Chest ID #21" : 355,
    "Lot Wilderness - East Chest ID #22" : 356,
    "Lot Wilderness - East Chest ID #23" : 357,
    "Lot Wilderness - East Chest ID #24" : 358,
    "Lot Wilderness - East Chest ID #25" : 359,
    "Lot Wilderness - East Chest ID #26" : 360,
    "Lot Wilderness - East Chest ID #27" : 361,
    "Lot Wilderness - East Chest ID #28" : 362,
    "Lot Wilderness - East Chest ID #29" : 363,
    "Lot Wilderness - East Chest ID #30" : 364,
    "Lot Wilderness - East Chest ID #31" : 365,
    # Lot Wilderness - West
    "Lot Wilderness - West Chest ID #32" : 366,
    "Lot Wilderness - West Chest ID #33" : 367,
    "Lot Wilderness - West Chest ID #34" : 368,
    "Lot Wilderness - West Chest ID #35" : 369,
    "Lot Wilderness - West Chest ID #36" : 370,
    "Lot Wilderness - West Chest ID #37" : 371,
    "Lot Wilderness - West Chest ID #38" : 372,
    "Lot Wilderness - West Chest ID #40" : 373,
    "Lot Wilderness - West Chest ID #41" : 374,
    # Lounge
    "Lounge Chest ID #646" : 375,
    # Maintenance Room
    "Maintenance Room Chest ID #707" : 376,
    # Marumaro's House - 1F
    "Marumaro's House - 1F Chest ID #990" : 377,
    "Marumaro's House - 1F Chest ID #991" : 378,
    # Mecha Base - 1F
    "Mecha Base - 1F Chest ID #419" : 379,
    "Mecha Base - 1F Chest ID #420" : 380,
    "Mecha Base - 1F Chest ID #421" : 381,
    "Mecha Base - 1F Chest ID #422" : 382,
    "Mecha Base - 1F Chest ID #423" : 383,
    "Mecha Base - 1F Chest ID #424" : 384,
    # Mecha Base - 2F
    "Mecha Base - 2F Chest ID #425" : 385,
    "Mecha Base - 2F Chest ID #426" : 386,
    "Mecha Base - 2F Chest ID #427" : 387,
    "Mecha Base - 2F Chest ID #428" : 388,
    # Mecha Base - 3F
    "Mecha Base - 3F Chest ID #429" : 389,
    "Mecha Base - 3F Chest ID #430" : 390,
    "Mecha Base - 3F Chest ID #431" : 391,
    "Mecha Base - 3F Chest ID #432" : 392,
    "Mecha Base - 3F Chest ID #433" : 393,
    "Mecha Base - 3F Chest ID #434" : 394,
    "Mecha Base - 3F Chest ID #435" : 395,
    "Mecha Base - 3F Chest ID #436" : 396,
    "Mecha Base - 3F Chest ID #437" : 397,
    # Mecha Base - 4F
    "Mecha Base - 4F Chest ID #438" : 398,
    "Mecha Base - 4F Chest ID #439" : 399,
    "Mecha Base - 4F Chest ID #440" : 400,
    "Mecha Base - 4F Chest ID #441" : 401,
    "Mecha Base - 4F Chest ID #442" : 402,
    # Mecha Base - Top Floor
    "Mecha Base - Top Floor Chest ID #444" : 403,
    # Mecha Robo Cube
    "Mecha Robo Cube Chest ID #769" : 404,
    "Mecha Robo Cube Chest ID #772" : 405,
    "Mecha Robo Cube Chest ID #773" : 406,
    "Mecha Robo Cube Chest ID #774" : 407,
    "Mecha Robo Cube Chest ID #775" : 408,
    "Mecha Robo Cube Chest ID #776" : 409,
    "Mecha Robo Cube Chest ID #777" : 410,
    "Mecha Robo Cube Chest ID #778" : 411,
    "Mecha Robo Cube Chest ID #779" : 412,
    "Mecha Robo Cube Chest ID #780" : 413,
    # Mechat Crash Site
    "Mechat Crash Site Chest ID #551" : 414,
    "Mechat Crash Site Chest ID #552" : 415,
    "Mechat Crash Site Chest ID #553" : 416,
    "Mechat Crash Site Chest ID #554" : 417,
    "Mechat Crash Site Chest ID #982" : 418,
    # Minister of State's Hall
    "Minister of State's Hall Chest ID #652" : 419,
    # Mr. Bederay's House
    "Mr. Bederay's House Chest ID #1044" : 420,
    # Mural Town
    "Mural Town Chest ID #598" : 421,
    "Mural Town Chest ID #600" : 422,
    "Mural Town Chest ID #601" : 423,
    "Mural Town Chest ID #602" : 424,
    "Mural Town Chest ID #603" : 425,
    "Mural Town Chest ID #604" : 426,
    "Mural Town Chest ID #605" : 427,
    "Mural Town Chest ID #606" : 428,
    "Mural Town Chest ID #607" : 429,
    "Mural Town Chest ID #608" : 430,
    # Mural Valley - East
    "Mural Valley - East Chest ID #200" : 431,
    "Mural Valley - East Chest ID #201" : 432,
    "Mural Valley - East Chest ID #202" : 433,
    "Mural Valley - East Chest ID #203" : 434,
    "Mural Valley - East Chest ID #204" : 435,
    "Mural Valley - East Chest ID #205" : 436,
    "Mural Valley - East Chest ID #206" : 437,
    "Mural Valley - East Chest ID #207" : 438,
    "Mural Valley - East Chest ID #208" : 439,
    "Mural Valley - East Chest ID #209" : 440,
    "Mural Valley - East Chest ID #210" : 441,
    "Mural Valley - East Chest ID #211" : 442,
    "Mural Valley - East Chest ID #212" : 443,
    "Mural Valley - East Chest ID #213" : 444,
    "Mural Valley - East Chest ID #214" : 445,
    "Mural Valley - East Chest ID #215" : 446,
    "Mural Valley - East Chest ID #216" : 447,
    "Mural Valley - East Chest ID #217" : 448,
    "Mural Valley - East Chest ID #218" : 449,
    "Mural Valley - East Chest ID #219" : 450,
    "Mural Valley - East Chest ID #221" : 451,
    "Mural Valley - East Chest ID #223" : 452,
    "Mural Valley - East Chest ID #225" : 453,
    "Mural Valley - East Chest ID #227" : 454,
    "Mural Valley - East Chest ID #229" : 455,
    "Mural Valley - East Chest ID #231" : 456,
    "Mural Valley - East Chest ID #232" : 457,
    # Mural Valley - West
    "Mural Valley - West Chest ID #174" : 458,
    "Mural Valley - West Chest ID #175" : 459,
    "Mural Valley - West Chest ID #176" : 460,
    "Mural Valley - West Chest ID #178" : 461,
    "Mural Valley - West Chest ID #179" : 462,
    "Mural Valley - West Chest ID #182" : 463,
    "Mural Valley - West Chest ID #184" : 464,
    "Mural Valley - West Chest ID #185" : 465,
    "Mural Valley - West Chest ID #186" : 466,
    "Mural Valley - West Chest ID #187" : 467,
    "Mural Valley - West Chest ID #188" : 468,
    "Mural Valley - West Chest ID #190" : 469,
    "Mural Valley - West Chest ID #192" : 470,
    "Mural Valley - West Chest ID #194" : 471,
    "Mural Valley - West Chest ID #195" : 472,
    "Mural Valley - West Chest ID #196" : 473,
    "Mural Valley - West Chest ID #197" : 474,
    "Mural Valley - West Chest ID #198" : 475,
    # Nene's Fortress - 1F Hallway
    "Nene's Fortress - 1F Hallway Chest ID #328" : 476,
    "Nene's Fortress - 1F Hallway Chest ID #329" : 477,
    "Nene's Fortress - 1F Hallway Chest ID #330" : 478,
    # Nene's Fortress - 2F Hallway
    "Nene's Fortress - 2F Hallway Chest ID #331" : 479,
    "Nene's Fortress - 2F Hallway Chest ID #332" : 480,
    "Nene's Fortress - 2F Hallway Chest ID #334" : 481,
    # Nene's Fortress - 3F Hallway
    "Nene's Fortress - 3F Hallway Chest ID #335" : 482,
    "Nene's Fortress - 3F Hallway Chest ID #337" : 483,
    # Nene's Fortress - 4F Hallway
    "Nene's Fortress - 4F Hallway Chest ID #338" : 484,
    "Nene's Fortress - 4F Hallway Chest ID #339" : 485,
    # Nene's Fortress - 5F Hallway
    "Nene's Fortress - 5F Hallway Chest ID #340" : 486,
    "Nene's Fortress - 5F Hallway Chest ID #341" : 487,
    "Nene's Fortress - 5F Hallway Chest ID #342" : 488,
    "Nene's Fortress - 5F Hallway Chest ID #343" : 489,
    # Noluta Village
    "Noluta Village Chest ID #748" : 490,
    "Noluta Village Chest ID #749" : 491,
    "Noluta Village Chest ID #751" : 492,
    # Old Lady's House - 1F
    "Old Lady's House - 1F Chest ID #1052" : 493,
    "Old Lady's House - 1F Chest ID #1053" : 494,
    # Old Lady's House - 2F
    "Old Lady's House - 2F Chest ID #1054" : 495,
    "Old Lady's House - 2F Chest ID #1055" : 496,
    # Old Man's House
    "Old Man's House Chest ID #1065" : 497,
    "Old Man's House Chest ID #1066" : 498,
    "Old Man's House Chest ID #1067" : 499,
    "Old Man's House Chest ID #1068" : 500,
    "Old Man's House Chest ID #986" : 501,
    # Pachess Town
    "Pachess Town Chest ID #714" : 502,
    "Pachess Town Chest ID #715" : 503,
    "Pachess Town Chest ID #716" : 504,
    "Pachess Town Chest ID #717" : 505,
    "Pachess Town Chest ID #719" : 506,
    "Pachess Town Chest ID #720" : 507,
    "Pachess Town Chest ID #721" : 508,
    "Pachess Town Chest ID #722" : 509,
    "Pachess Town Chest ID #723" : 510,
    "Pachess Town Chest ID #724" : 511,
    # Pachess Town - Underground
    "Pachess Town - Underground Chest ID #1088" : 512,
    "Pachess Town - Underground Chest ID #323" : 513,
    "Pachess Town - Underground Chest ID #324" : 514,
    "Pachess Town - Underground Chest ID #326" : 515,
    # Pacifist's House 
    "Pacifist's House  Chest ID #1043" : 516,
    # Plant-Lover's House - 1F
    "Plant-Lover's House - 1F Chest ID #985" : 517,
    "Plant-Lover's House - 1F Chest ID #987" : 518,
    "Plant-Lover's House - 1F Chest ID #988" : 519,
    "Plant-Lover's House - 1F Chest ID #989" : 520,
    # Primitive Cube
    "Primitive Cube Chest ID #456" : 521,
    # Primitive Cube - Cauldron Chamber
    "Primitive Cube - Cauldron Chamber Chest ID #494" : 522,
    "Primitive Cube - Cauldron Chamber Chest ID #495" : 523,
    "Primitive Cube - Cauldron Chamber Chest ID #496" : 524,
    "Primitive Cube - Cauldron Chamber Chest ID #497" : 525,
    # Primitive Cube - Level 1
    "Primitive Cube - Level 1 Chest ID #457" : 526,
    "Primitive Cube - Level 1 Chest ID #458" : 527,
    "Primitive Cube - Level 1 Chest ID #459" : 528,
    "Primitive Cube - Level 1 Chest ID #460" : 529,
    "Primitive Cube - Level 1 Chest ID #461" : 530,
    "Primitive Cube - Level 1 Chest ID #462" : 531,
    "Primitive Cube - Level 1 Chest ID #463" : 532,
    "Primitive Cube - Level 1 Chest ID #464" : 533,
    "Primitive Cube - Level 1 Chest ID #465" : 534,
    "Primitive Cube - Level 1 Chest ID #466" : 535,
    "Primitive Cube - Level 1 Chest ID #467" : 536,
    "Primitive Cube - Level 1 Chest ID #468" : 537,
    "Primitive Cube - Level 1 Chest ID #469" : 538,
    "Primitive Cube - Level 1 Chest ID #470" : 539,
    "Primitive Cube - Level 1 Chest ID #471" : 540,
    "Primitive Cube - Level 1 Chest ID #472" : 541,
    "Primitive Cube - Level 1 Chest ID #473" : 542,
    "Primitive Cube - Level 1 Chest ID #474" : 543,
    "Primitive Cube - Level 1 Chest ID #475" : 544,
    "Primitive Cube - Level 1 Chest ID #476" : 545,
    "Primitive Cube - Level 1 Chest ID #477" : 546,
    "Primitive Cube - Level 1 Chest ID #478" : 547,
    "Primitive Cube - Level 1 Chest ID #479" : 548,
    "Primitive Cube - Level 1 Chest ID #480" : 549,
    "Primitive Cube - Level 1 Chest ID #481" : 550,
    "Primitive Cube - Level 1 Chest ID #482" : 551,
    "Primitive Cube - Level 1 Chest ID #483" : 552,
    "Primitive Cube - Level 1 Chest ID #491" : 553,
    "Primitive Cube - Level 1 Chest ID #492" : 554,
    "Primitive Cube - Level 1 Chest ID #493" : 555,
    # Primitive Cube - Level 2
    "Primitive Cube - Level 2 Chest ID #484" : 556,
    "Primitive Cube - Level 2 Chest ID #485" : 557,
    "Primitive Cube - Level 2 Chest ID #486" : 558,
    "Primitive Cube - Level 2 Chest ID #487" : 559,
    "Primitive Cube - Level 2 Chest ID #488" : 560,
    "Primitive Cube - Level 2 Chest ID #489" : 561,
    "Primitive Cube - Level 2 Chest ID #490" : 562,
    "Primitive Cube - Level 2 Chest ID #535" : 563,
    "Primitive Cube - Level 2 Chest ID #536" : 564,
    # Private House
    "Private House Chest ID #1058" : 565,
    "Private House Chest ID #1059" : 566,
    "Private House Chest ID #1060" : 567,
    "Private House Chest ID #1061" : 568,
    "Private House Chest ID #992" : 569,
    # Private House - Village Outskirts
    "Private House - Village Outskirts Chest ID #1062" : 570,
    "Private House - Village Outskirts Chest ID #1063" : 571,
    "Private House - Village Outskirts Chest ID #1064" : 572,
    "Private House - Village Outskirts Chest ID #733" : 573,
    # Rebuilding Garage
    "Rebuilding Garage Chest ID #1036" : 574,
    "Rebuilding Garage Chest ID #1037" : 575,
    "Rebuilding Garage Chest ID #1038" : 576,
    "Rebuilding Garage Chest ID #708" : 577,
    # Road to Jibral
    "Road to Jibral Chest ID #233" : 578,
    "Road to Jibral Chest ID #234" : 579,
    # Scholar's House
    "Scholar's House Chest ID #1083" : 580,
    # Sea Cube - Deepest Area
    "Sea Cube - Deepest Area Chest ID #408" : 581,
    "Sea Cube - Deepest Area Chest ID #409" : 582,
    "Sea Cube - Deepest Area Chest ID #412" : 583,
    "Sea Cube - Deepest Area Chest ID #413" : 584,
    "Sea Cube - Deepest Area Chest ID #414" : 585,
    "Sea Cube - Deepest Area Chest ID #415" : 586,
    # Sea Cube - Hall
    "Sea Cube - Hall Chest ID #418" : 587,
    # Sea Cube - Level 1
    "Sea Cube - Level 1 Chest ID #393" : 588,
    "Sea Cube - Level 1 Chest ID #394" : 589,
    "Sea Cube - Level 1 Chest ID #395" : 590,
    # Sea Cube - Level 2
    "Sea Cube - Level 2 Chest ID #396" : 591,
    "Sea Cube - Level 2 Chest ID #397" : 592,
    "Sea Cube - Level 2 Chest ID #398" : 593,
    "Sea Cube - Level 2 Chest ID #399" : 594,
    "Sea Cube - Level 2 Chest ID #400" : 595,
    # Sea Cube - Level 3
    "Sea Cube - Level 3 Chest ID #404" : 596,
    "Sea Cube - Level 3 Chest ID #405" : 597,
    "Sea Cube - Level 3 Chest ID #406" : 598,
    "Sea Cube - Level 3 Chest ID #407" : 599,
    # Senior Minister's Hall
    "Senior Minister's Hall Chest ID #641" : 600,
    "Senior Minister's Hall Chest ID #642" : 601,
    "Senior Minister's Hall Chest ID #649" : 602,
    # Shady Room
    "Shady Room Chest ID #1014" : 603,
    "Shady Room Chest ID #1015" : 604,
    "Shady Room Chest ID #630" : 605,
    "Shady Room Chest ID #631" : 606,
    "Shady Room Chest ID #632" : 607,
    "Shady Room Chest ID #633" : 608,
    "Shady Room Chest ID #634" : 609,
    # Sheep Tribe Camp - Forest
    "Sheep Tribe Camp - Forest Chest ID #572" : 610,
    "Sheep Tribe Camp - Forest Chest ID #573" : 611,
    "Sheep Tribe Camp - Forest Chest ID #574" : 612,
    "Sheep Tribe Camp - Forest Chest ID #575" : 613,
    # Sheep Tribe Camp - Lal Mountains
    "Sheep Tribe Camp - Lal Mountains Chest ID #1092" : 614,
    "Sheep Tribe Camp - Lal Mountains Chest ID #1093" : 615,
    "Sheep Tribe Camp - Lal Mountains Chest ID #1094" : 616,
    "Sheep Tribe Camp - Lal Mountains Chest ID #1095" : 617,
    "Sheep Tribe Camp - Lal Mountains Chest ID #1096" : 618,
    "Sheep Tribe Camp - Lal Mountains Chest ID #1097" : 619,
    "Sheep Tribe Camp - Lal Mountains Chest ID #1098" : 620,
    "Sheep Tribe Camp - Lal Mountains Chest ID #755" : 621,
    "Sheep Tribe Camp - Lal Mountains Chest ID #756" : 622,
    "Sheep Tribe Camp - Lal Mountains Chest ID #757" : 623,
    "Sheep Tribe Camp - Lal Mountains Chest ID #758" : 624,
    "Sheep Tribe Camp - Lal Mountains Chest ID #759" : 625,
    "Sheep Tribe Camp - Lal Mountains Chest ID #760" : 626,
    "Sheep Tribe Camp - Lal Mountains Chest ID #761" : 627,
    "Sheep Tribe Camp - Lal Mountains Chest ID #762" : 628,
    # Sheep Tribe Camp - Wilderness
    "Sheep Tribe Camp - Wilderness Chest ID #557" : 629,
    "Sheep Tribe Camp - Wilderness Chest ID #559" : 630,
    "Sheep Tribe Camp - Wilderness Chest ID #560" : 631,
    "Sheep Tribe Camp - Wilderness Chest ID #561" : 632,
    "Sheep Tribe Camp - Wilderness Chest ID #562" : 633,
    "Sheep Tribe Camp - Wilderness Chest ID #563" : 634,
    # Shu's House
    "Shu's House Chest ID #993" : 635,
    "Shu's House Chest ID #994" : 636,
    # Soldiers' Waiting Quarters
    "Soldiers' Waiting Quarters Chest ID #1011" : 637,
    "Soldiers' Waiting Quarters Chest ID #1012" : 638,
    "Soldiers' Waiting Quarters Chest ID #1013" : 639,
    "Soldiers' Waiting Quarters Chest ID #655" : 640,
    "Soldiers' Waiting Quarters Chest ID #656" : 641,
    # Spell and Accessory Shop
    "Spell and Accessory Shop Chest ID #1072" : 642,
    "Spell and Accessory Shop Chest ID #1073" : 643,
    "Spell and Accessory Shop Chest ID #668" : 644,
    "Spell and Accessory Shop Chest ID #669" : 645,
    # Sura-Sura's Friend's House
    "Sura-Sura's Friend's House Chest ID #1025" : 646,
    "Sura-Sura's Friend's House Chest ID #1026" : 647,
    "Sura-Sura's Friend's House Chest ID #1027" : 648,
    "Sura-Sura's Friend's House Chest ID #1028" : 649,
    # Talta Village
    "Talta Village Chest ID #1110" : 650,
    "Talta Village Chest ID #1111" : 651,
    "Talta Village Chest ID #550" : 652,
    "Talta Village Chest ID #585" : 653,
    "Talta Village Chest ID #586" : 654,
    "Talta Village Chest ID #591" : 655,
    "Talta Village Chest ID #592" : 656,
    "Talta Village Chest ID #593" : 657,
    "Talta Village Chest ID #594" : 658,
    "Talta Village Chest ID #595" : 659,
    "Talta Village Chest ID #596" : 660,
    "Talta Village Chest ID #736" : 661,
    "Talta Village Chest ID #737" : 662,
    "Talta Village Chest ID #738" : 663,
    "Talta Village Chest ID #740" : 664,
    "Talta Village Chest ID #741" : 665,
    "Talta Village Chest ID #742" : 666,
    "Talta Village Chest ID #743" : 667,
    # Talta Village Camp
    "Talta Village Camp Chest ID #609" : 668,
    "Talta Village Camp Chest ID #611" : 669,
    "Talta Village Camp Chest ID #612" : 670,
    "Talta Village Camp Chest ID #613" : 671,
    # Town Hall
    "Town Hall Chest ID #570" : 672,
    "Town Hall Chest ID #571" : 673,
    "Town Hall Chest ID #578" : 674,
    "Town Hall Chest ID #984" : 675,
    # Treasure Storehouse
    "Treasure Storehouse Chest ID #526" : 676,
    "Treasure Storehouse Chest ID #527" : 677,
    "Treasure Storehouse Chest ID #528" : 678,
    "Treasure Storehouse Chest ID #530" : 679,
    "Treasure Storehouse Chest ID #531" : 680,
    "Treasure Storehouse Chest ID #532" : 681,
    "Treasure Storehouse Chest ID #533" : 682,
    # Treasure Storehouse - 1B
    "Treasure Storehouse - 1B Chest ID #503" : 683,
    "Treasure Storehouse - 1B Chest ID #504" : 684,
    "Treasure Storehouse - 1B Chest ID #505" : 685,
    "Treasure Storehouse - 1B Chest ID #506" : 686,
    "Treasure Storehouse - 1B Chest ID #507" : 687,
    # Treasure Storehouse - 2B
    "Treasure Storehouse - 2B Chest ID #521" : 688,
    "Treasure Storehouse - 2B Chest ID #522" : 689,
    "Treasure Storehouse - 2B Chest ID #523" : 690,
    "Treasure Storehouse - 2B Chest ID #524" : 691,
    # Underground River
    "Underground River Chest ID #278" : 692,
    "Underground River Chest ID #279" : 693,
    "Underground River Chest ID #280" : 694,
    "Underground River Chest ID #281" : 695,
    "Underground River Chest ID #282" : 696,
    "Underground River Chest ID #283" : 697,
    "Underground River Chest ID #284" : 698,
    "Underground River Chest ID #285" : 699,
    "Underground River Chest ID #286" : 700,
    "Underground River Chest ID #287" : 701,
    # Undersea Caverns
    "Undersea Caverns Chest ID #104" : 702,
    "Undersea Caverns Chest ID #105" : 703,
    "Undersea Caverns Chest ID #107" : 704,
    "Undersea Caverns Chest ID #108" : 705,
    "Undersea Caverns Chest ID #109" : 706,
    "Undersea Caverns Chest ID #110" : 707,
    "Undersea Caverns Chest ID #111" : 708,
    "Undersea Caverns Chest ID #112" : 709,
    "Undersea Caverns Chest ID #113" : 710,
    "Undersea Caverns Chest ID #114" : 711,
    "Undersea Caverns Chest ID #534" : 712,
    "Undersea Caverns Chest ID #97" : 713,
    # Upper Mecha Base - 1F
    "Upper Mecha Base - 1F Chest ID #445" : 714,
    "Upper Mecha Base - 1F Chest ID #446" : 715,
    # Upper Mecha Base - 2F
    "Upper Mecha Base - 2F Chest ID #447" : 716,
    "Upper Mecha Base - 2F Chest ID #448" : 717,
    "Upper Mecha Base - 2F Chest ID #449" : 718,
    # Upper Mecha Base - 3F
    "Upper Mecha Base - 3F Chest ID #450" : 719,
    "Upper Mecha Base - 3F Chest ID #451" : 720,
    "Upper Mecha Base - 3F Chest ID #452" : 721,
    # Upper Mecha Base - 4F
    "Upper Mecha Base - 4F Chest ID #453" : 722,
    "Upper Mecha Base - 4F Chest ID #454" : 723,
    # Upper Mecha Base - Top Floor
    "Upper Mecha Base - Top Floor Chest ID #455" : 724,
    # Vase Workshop
    "Vase Workshop Chest ID #679" : 725,
    # Village Chief's House - Basement
    "Village Chief's House - Basement Chest ID #577" : 726,
    # Waiting Room - 1F
    "Waiting Room - 1F Chest ID #1029" : 727,
    "Waiting Room - 1F Chest ID #1030" : 728,
    "Waiting Room - 1F Chest ID #705" : 729,
    # Waiting Room - 2F
    "Waiting Room - 2F Chest ID #1031" : 730,
    # Wire Highlands
    "Wire Highlands Chest ID #309" : 731,
    "Wire Highlands Chest ID #310" : 732,
    "Wire Highlands Chest ID #311" : 733,
    "Wire Highlands Chest ID #312" : 734,
    "Wire Highlands Chest ID #313" : 735,
    # World - Canyon - East
    "World Map Chest ID #906" : 736,
    "World Map Chest ID #907" : 737,
    "World Map Chest ID #908" : 738,
    "World Map Chest ID #909" : 739,
    "World Map Chest ID #910" : 740,
    "World Map Chest ID #911" : 741,
    "World Map Chest ID #912" : 742,
    "World Map Chest ID #913" : 743,
    # World - Canyon - West
    "World Map Chest ID #920" : 744,
    "World Map Chest ID #942" : 745,
    "World Map Chest ID #943" : 746,
    # World - Coastal Road
    "World Map Chest ID #879" : 747,
    "World Map Chest ID #881" : 748,
    # World - Eastern Deserted Island
    "World Map Chest ID #973" : 749,
    "World Map Chest ID #974" : 750,
    # World - Eastern Jibral Plains
    "World Map Chest ID #887" : 751,
    "World Map Chest ID #888" : 752,
    "World Map Chest ID #890" : 753,
    # World - Eastern Lot Wilderness 
    "World Map Chest ID #853" : 754,
    "World Map Chest ID #854" : 755,
    "World Map Chest ID #855" : 756,
    "World Map Chest ID #856" : 757,
    # World - Exile Forest - North
    "World Map Chest ID #893" : 758,
    "World Map Chest ID #894" : 759,
    # World - Giant Snow Fields
    "World Map Chest ID #945" : 760,
    "World Map Chest ID #946" : 761,
    "World Map Chest ID #947" : 762,
    "World Map Chest ID #948" : 763,
    "World Map Chest ID #949" : 764,
    "World Map Chest ID #950" : 765,
    "World Map Chest ID #951" : 766,
    "World Map Chest ID #952" : 767,
    # World - Great Desert
    "World Map Chest ID #965" : 768,
    "World Map Chest ID #966" : 769,
    "World Map Chest ID #967" : 770,
    "World Map Chest ID #968" : 771,
    "World Map Chest ID #969" : 772,
    "World Map Chest ID #970" : 773,
    "World Map Chest ID #971" : 774,
    "World Map Chest ID #972" : 775,
    # World - Gul Highlands
    "World Map Chest ID #870" : 776,
    "World Map Chest ID #871" : 777,
    "World Map Chest ID #872" : 778,
    "World Map Chest ID #873" : 779,
    "World Map Chest ID #874" : 780,
    "World Map Chest ID #875" : 781,
    # World - Gul Mountains
    "World Map Chest ID #876" : 782,
    "World Map Chest ID #877" : 783,
    # World - Island of the Dead
    "World Map Chest ID #869" : 784,
    # World - Jibral Highlands
    "World Map Chest ID #898" : 785,
    "World Map Chest ID #899" : 786,
    "World Map Chest ID #900" : 787,
    "World Map Chest ID #901" : 788,
    "World Map Chest ID #902" : 789,
    # World - Lago Village - South
    "World Map Chest ID #863" : 790,
    # World - Lal Highlands
    "World Map Chest ID #960" : 791,
    # World - Near Alumaru Village
    "World Map Chest ID #897" : 792,
    # World - Near Devour Village
    "World Map Chest ID #944" : 793,
    # World - Near Exile Forest
    "World Map Chest ID #891" : 794,
    "World Map Chest ID #892" : 795,
    "World Map Chest ID #895" : 796,
    "World Map Chest ID #896" : 797,
    # World - Near Jibral Castle
    "World Map Chest ID #889" : 798,
    # World - Near Kelaso Village
    "World Map Chest ID #979" : 799,
    "World Map Chest ID #980" : 800,
    "World Map Chest ID #981" : 801,
    # World - Near Mechat Crash Site
    "World Map Chest ID #850" : 802,
    "World Map Chest ID #851" : 803,
    "World Map Chest ID #852" : 804,
    # World - Near Pachess Town
    "World Map Chest ID #915" : 805,
    "World Map Chest ID #916" : 806,
    # World - Near Slender Rock
    "World Map Chest ID #919" : 807,
    # World - Near Talta Village
    "World Map Chest ID #878" : 808,
    "World Map Chest ID #880" : 809,
    # World - Noluta Village - West
    "World Map Chest ID #953" : 810,
    "World Map Chest ID #954" : 811,
    "World Map Chest ID #955" : 812,
    "World Map Chest ID #956" : 813,
    "World Map Chest ID #957" : 814,
    # World - Northern Giant Ice Fields
    "World Map Chest ID #921" : 815,
    "World Map Chest ID #922" : 816,
    "World Map Chest ID #923" : 817,
    "World Map Chest ID #924" : 818,
    "World Map Chest ID #925" : 819,
    "World Map Chest ID #926" : 820,
    "World Map Chest ID #927" : 821,
    "World Map Chest ID #928" : 822,
    "World Map Chest ID #929" : 823,
    # World - Northern Jibral Plains
    "World Map Chest ID #882" : 824,
    # World - Northern Lal Mountains
    "World Map Chest ID #958" : 825,
    "World Map Chest ID #959" : 826,
    # World - Pachess Plateau 
    "World Map Chest ID #914" : 827,
    "World Map Chest ID #917" : 828,
    "World Map Chest ID #918" : 829,
    # World - Southern Deserted Island
    "World Map Chest ID #976" : 830,
    # World - Southern Giant Ice Fields
    "World Map Chest ID #930" : 831,
    "World Map Chest ID #931" : 832,
    "World Map Chest ID #932" : 833,
    "World Map Chest ID #933" : 834,
    "World Map Chest ID #934" : 835,
    "World Map Chest ID #935" : 836,
    "World Map Chest ID #936" : 837,
    "World Map Chest ID #937" : 838,
    "World Map Chest ID #938" : 839,
    "World Map Chest ID #939" : 840,
    "World Map Chest ID #940" : 841,
    "World Map Chest ID #941" : 842,
    # World - Southern Lal Mountains
    "World Map Chest ID #961" : 843,
    "World Map Chest ID #962" : 844,
    "World Map Chest ID #963" : 845,
    "World Map Chest ID #964" : 846,
    # World - Southwestern Deserted Island
    "World Map Chest ID #975" : 847,
    # World - Western Deserted Island
    "World Map Chest ID #977" : 848,
    "World Map Chest ID #978" : 849,
    # World - Western Jibral Plains
    "World Map Chest ID #883" : 850,
    "World Map Chest ID #884" : 851,
    "World Map Chest ID #885" : 852,
    "World Map Chest ID #886" : 853,
    # World - Western Lot Wilderness 
    "World Map Chest ID #857" : 854,
    "World Map Chest ID #858" : 855,
    "World Map Chest ID #859" : 856,
    "World Map Chest ID #860" : 857,
    "World Map Chest ID #861" : 858,
    "World Map Chest ID #862" : 859,
    # World - Wetlands
    "World Map Chest ID #864" : 860,
    "World Map Chest ID #865" : 861,
    "World Map Chest ID #866" : 862,
    "World Map Chest ID #867" : 863,
    "World Map Chest ID #868" : 864,
    # World - Wire Highlands
    "World Map Chest ID #903" : 865,
    "World Map Chest ID #904" : 866,
    "World Map Chest ID #905" : 867,
    # Zola's Quarters
    "Zola's Quarters Chest ID #1009" : 868,
    "Zola's Quarters Chest ID #1010" : 869,
    "Zola's Quarters Chest ID #654" : 870,

    ##############
    # warpsanity #
    ##############

    # Warp Points
    "Activate Warp Device - Alumaru Village" : 871,
    "Activate Warp Device - Ancient Factory" : 872,
    "Activate Warp Device - Ancient Hospital Ruins" : 873,
    "Activate Warp Device - Ancient Prison - Moat" : 874,
    "Activate Warp Device - Baroy Town" : 875,
    "Activate Warp Device - Devour Village" : 876,
    "Activate Warp Device - Drill Machine" : 877,
    "Activate Warp Device - Forest Camp" : 878,
    "Activate Warp Device - Forest of the Dead" : 879,
    "Activate Warp Device - Gul Mountains" : 880,
    "Activate Warp Device - Jibral Castle Town" : 881,
    "Activate Warp Device - Kelaso Village" : 882,
    "Activate Warp Device - Lago Village" : 883,
    "Activate Warp Device - Lal Mountains Camp" : 884,
    "Activate Warp Device - Laser Field" : 885,
    "Activate Warp Device - Mecha-Robo Cube" : 886,
    "Activate Warp Device - Mural Town" : 887,
    "Activate Warp Device - Noluta Village" : 888,
    "Activate Warp Device - Pachess Town" : 889,
    "Activate Warp Device - Primitive Cube" : 890,
    "Activate Warp Device - Primitive Cube - Cauldron Chamber" : 891,
    "Activate Warp Device - Sea Cube" : 892,
    "Activate Warp Device - Talta Village" : 893,
    # Warp Points
    "Defeat Winking Patroller Boss Reward 0" : 894,
    "Defeat Winking Patroller Boss Reward 1" : 895,
    "Defeat Winking Patroller Boss Reward 10" : 896,
    "Defeat Winking Patroller Boss Reward 11" : 897,
    "Defeat Winking Patroller Boss Reward 12" : 898,
    "Defeat Winking Patroller Boss Reward 13" : 899,
    "Defeat Winking Patroller Boss Reward 14" : 900,
    "Defeat Winking Patroller Boss Reward 15" : 901,
    "Defeat Winking Patroller Boss Reward 16" : 902,
    "Defeat Winking Patroller Boss Reward 17" : 903,
    "Defeat Winking Patroller Boss Reward 18" : 904,
    "Defeat Winking Patroller Boss Reward 19" : 905,
    "Defeat Winking Patroller Boss Reward 2" : 906,
    "Defeat Winking Patroller Boss Reward 20" : 907,
    "Defeat Winking Patroller Boss Reward 21" : 908,
    "Defeat Winking Patroller Boss Reward 22" : 909,
    "Defeat Winking Patroller Boss Reward 3" : 910,
    "Defeat Winking Patroller Boss Reward 4" : 911,
    "Defeat Winking Patroller Boss Reward 5" : 912,
    "Defeat Winking Patroller Boss Reward 6" : 913,
    "Defeat Winking Patroller Boss Reward 7" : 914,
    "Defeat Winking Patroller Boss Reward 8" : 915,
    "Defeat Winking Patroller Boss Reward 9" : 916,

    ###############
    # skillsanity #
    ###############

    # Class Assassin
    "Class Assassin - Rank 11" : 917,
    "Class Assassin - Rank 14" : 918,
    "Class Assassin - Rank 17" : 919,
    "Class Assassin - Rank 2" : 920,
    "Class Assassin - Rank 20" : 921,
    "Class Assassin - Rank 23" : 922,
    "Class Assassin - Rank 26" : 923,
    "Class Assassin - Rank 29" : 924,
    "Class Assassin - Rank 32" : 925,
    "Class Assassin - Rank 35" : 926,
    "Class Assassin - Rank 5" : 927,
    "Class Assassin - Rank 8" : 928,
    # Class Barrier Magic
    "Class Barrier Magic - Rank 12" : 929,
    "Class Barrier Magic - Rank 15" : 930,
    "Class Barrier Magic - Rank 18" : 931,
    "Class Barrier Magic - Rank 21" : 932,
    "Class Barrier Magic - Rank 24" : 933,
    "Class Barrier Magic - Rank 27" : 934,
    "Class Barrier Magic - Rank 3" : 935,
    "Class Barrier Magic - Rank 30" : 936,
    "Class Barrier Magic - Rank 50" : 937,
    "Class Barrier Magic - Rank 6" : 938,
    "Class Barrier Magic - Rank 9" : 939,
    # Class Black Magic
    "Class Black Magic - Rank 12" : 940,
    "Class Black Magic - Rank 16" : 941,
    "Class Black Magic - Rank 20" : 942,
    "Class Black Magic - Rank 24" : 943,
    "Class Black Magic - Rank 28" : 944,
    "Class Black Magic - Rank 32" : 945,
    "Class Black Magic - Rank 36" : 946,
    "Class Black Magic - Rank 4" : 947,
    "Class Black Magic - Rank 8" : 948,
    # Class Generalist
    "Class Generalist - Rank 11" : 949,
    "Class Generalist - Rank 15" : 950,
    "Class Generalist - Rank 18" : 951,
    "Class Generalist - Rank 22" : 952,
    "Class Generalist - Rank 25" : 953,
    "Class Generalist - Rank 29" : 954,
    "Class Generalist - Rank 32" : 955,
    "Class Generalist - Rank 36" : 956,
    "Class Generalist - Rank 4" : 957,
    "Class Generalist - Rank 8" : 958,
    # Class Guardian
    "Class Guardian - Rank 12" : 959,
    "Class Guardian - Rank 15" : 960,
    "Class Guardian - Rank 18" : 961,
    "Class Guardian - Rank 21" : 962,
    "Class Guardian - Rank 24" : 963,
    "Class Guardian - Rank 27" : 964,
    "Class Guardian - Rank 3" : 965,
    "Class Guardian - Rank 30" : 966,
    "Class Guardian - Rank 33" : 967,
    "Class Guardian - Rank 6" : 968,
    "Class Guardian - Rank 9" : 969,
    # Class Monk
    "Class Monk - Rank 10" : 970,
    "Class Monk - Rank 13" : 971,
    "Class Monk - Rank 16" : 972,
    "Class Monk - Rank 19" : 973,
    "Class Monk - Rank 22" : 974,
    "Class Monk - Rank 25" : 975,
    "Class Monk - Rank 28" : 976,
    "Class Monk - Rank 31" : 977,
    "Class Monk - Rank 4" : 978,
    "Class Monk - Rank 7" : 979,
    # Class Support Magic
    "Class Support Magic - Rank 11" : 980,
    "Class Support Magic - Rank 15" : 981,
    "Class Support Magic - Rank 19" : 982,
    "Class Support Magic - Rank 23" : 983,
    "Class Support Magic - Rank 27" : 984,
    "Class Support Magic - Rank 3" : 985,
    "Class Support Magic - Rank 31" : 986,
    "Class Support Magic - Rank 35" : 987,
    "Class Support Magic - Rank 7" : 988,
    # Class Sword Master
    "Class Sword Master - Rank 11" : 989,
    "Class Sword Master - Rank 14" : 990,
    "Class Sword Master - Rank 17" : 991,
    "Class Sword Master - Rank 2" : 992,
    "Class Sword Master - Rank 20" : 993,
    "Class Sword Master - Rank 23" : 994,
    "Class Sword Master - Rank 26" : 995,
    "Class Sword Master - Rank 29" : 996,
    "Class Sword Master - Rank 32" : 997,
    "Class Sword Master - Rank 5" : 998,
    "Class Sword Master - Rank 8" : 999,
    # Class White Magic
    "Class White Magic - Rank 12" : 1000,
    "Class White Magic - Rank 15" : 1001,
    "Class White Magic - Rank 18" : 1002,
    "Class White Magic - Rank 21" : 1003,
    "Class White Magic - Rank 24" : 1004,
    "Class White Magic - Rank 27" : 1005,
    "Class White Magic - Rank 3" : 1006,
    "Class White Magic - Rank 30" : 1007,
    "Class White Magic - Rank 33" : 1008,
    "Class White Magic - Rank 6" : 1009,
    "Class White Magic - Rank 9" : 1010,
    # Class Assassin - Jiro
    "Class Assassin - Jiro - Rank 11" : 1011,
    "Class Assassin - Jiro - Rank 14" : 1012,
    "Class Assassin - Jiro - Rank 17" : 1013,
    "Class Assassin - Jiro - Rank 2" : 1014,
    "Class Assassin - Jiro - Rank 20" : 1015,
    "Class Assassin - Jiro - Rank 23" : 1016,
    "Class Assassin - Jiro - Rank 26" : 1017,
    "Class Assassin - Jiro - Rank 29" : 1018,
    "Class Assassin - Jiro - Rank 32" : 1019,
    "Class Assassin - Jiro - Rank 35" : 1020,
    "Class Assassin - Jiro - Rank 5" : 1021,
    "Class Assassin - Jiro - Rank 8" : 1022,
    # Class Assassin - Kluke
    "Class Assassin - Kluke - Rank 11" : 1023,
    "Class Assassin - Kluke - Rank 14" : 1024,
    "Class Assassin - Kluke - Rank 17" : 1025,
    "Class Assassin - Kluke - Rank 2" : 1026,
    "Class Assassin - Kluke - Rank 20" : 1027,
    "Class Assassin - Kluke - Rank 23" : 1028,
    "Class Assassin - Kluke - Rank 26" : 1029,
    "Class Assassin - Kluke - Rank 29" : 1030,
    "Class Assassin - Kluke - Rank 32" : 1031,
    "Class Assassin - Kluke - Rank 35" : 1032,
    "Class Assassin - Kluke - Rank 5" : 1033,
    "Class Assassin - Kluke - Rank 8" : 1034,
    # Class Assassin - Marumaro
    "Class Assassin - Marumaro - Rank 11" : 1035,
    "Class Assassin - Marumaro - Rank 14" : 1036,
    "Class Assassin - Marumaro - Rank 17" : 1037,
    "Class Assassin - Marumaro - Rank 2" : 1038,
    "Class Assassin - Marumaro - Rank 20" : 1039,
    "Class Assassin - Marumaro - Rank 23" : 1040,
    "Class Assassin - Marumaro - Rank 26" : 1041,
    "Class Assassin - Marumaro - Rank 29" : 1042,
    "Class Assassin - Marumaro - Rank 32" : 1043,
    "Class Assassin - Marumaro - Rank 35" : 1044,
    "Class Assassin - Marumaro - Rank 5" : 1045,
    "Class Assassin - Marumaro - Rank 8" : 1046,
    # Class Assassin - Shu
    "Class Assassin - Shu - Rank 11" : 1047,
    "Class Assassin - Shu - Rank 14" : 1048,
    "Class Assassin - Shu - Rank 17" : 1049,
    "Class Assassin - Shu - Rank 2" : 1050,
    "Class Assassin - Shu - Rank 20" : 1051,
    "Class Assassin - Shu - Rank 23" : 1052,
    "Class Assassin - Shu - Rank 26" : 1053,
    "Class Assassin - Shu - Rank 29" : 1054,
    "Class Assassin - Shu - Rank 32" : 1055,
    "Class Assassin - Shu - Rank 35" : 1056,
    "Class Assassin - Shu - Rank 5" : 1057,
    "Class Assassin - Shu - Rank 8" : 1058,
    # Class Assassin - Zola
    "Class Assassin - Zola - Rank 11" : 1059,
    "Class Assassin - Zola - Rank 14" : 1060,
    "Class Assassin - Zola - Rank 17" : 1061,
    "Class Assassin - Zola - Rank 2" : 1062,
    "Class Assassin - Zola - Rank 20" : 1063,
    "Class Assassin - Zola - Rank 23" : 1064,
    "Class Assassin - Zola - Rank 26" : 1065,
    "Class Assassin - Zola - Rank 29" : 1066,
    "Class Assassin - Zola - Rank 32" : 1067,
    "Class Assassin - Zola - Rank 35" : 1068,
    "Class Assassin - Zola - Rank 5" : 1069,
    "Class Assassin - Zola - Rank 8" : 1070,
    # Class Barrier Magic - Jiro
    "Class Barrier Magic - Jiro - Rank 12" : 1071,
    "Class Barrier Magic - Jiro - Rank 15" : 1072,
    "Class Barrier Magic - Jiro - Rank 18" : 1073,
    "Class Barrier Magic - Jiro - Rank 21" : 1074,
    "Class Barrier Magic - Jiro - Rank 24" : 1075,
    "Class Barrier Magic - Jiro - Rank 27" : 1076,
    "Class Barrier Magic - Jiro - Rank 3" : 1077,
    "Class Barrier Magic - Jiro - Rank 30" : 1078,
    "Class Barrier Magic - Jiro - Rank 50" : 1079,
    "Class Barrier Magic - Jiro - Rank 6" : 1080,
    "Class Barrier Magic - Jiro - Rank 9" : 1081,
    # Class Barrier Magic - Kluke
    "Class Barrier Magic - Kluke - Rank 12" : 1082,
    "Class Barrier Magic - Kluke - Rank 15" : 1083,
    "Class Barrier Magic - Kluke - Rank 18" : 1084,
    "Class Barrier Magic - Kluke - Rank 21" : 1085,
    "Class Barrier Magic - Kluke - Rank 24" : 1086,
    "Class Barrier Magic - Kluke - Rank 27" : 1087,
    "Class Barrier Magic - Kluke - Rank 3" : 1088,
    "Class Barrier Magic - Kluke - Rank 30" : 1089,
    "Class Barrier Magic - Kluke - Rank 50" : 1090,
    "Class Barrier Magic - Kluke - Rank 6" : 1091,
    "Class Barrier Magic - Kluke - Rank 9" : 1092,
    # Class Barrier Magic - Marumaro
    "Class Barrier Magic - Marumaro - Rank 12" : 1093,
    "Class Barrier Magic - Marumaro - Rank 15" : 1094,
    "Class Barrier Magic - Marumaro - Rank 18" : 1095,
    "Class Barrier Magic - Marumaro - Rank 21" : 1096,
    "Class Barrier Magic - Marumaro - Rank 24" : 1097,
    "Class Barrier Magic - Marumaro - Rank 27" : 1098,
    "Class Barrier Magic - Marumaro - Rank 3" : 1099,
    "Class Barrier Magic - Marumaro - Rank 30" : 1100,
    "Class Barrier Magic - Marumaro - Rank 50" : 1101,
    "Class Barrier Magic - Marumaro - Rank 6" : 1102,
    "Class Barrier Magic - Marumaro - Rank 9" : 1103,
    # Class Barrier Magic - Shu
    "Class Barrier Magic - Shu - Rank 12" : 1104,
    "Class Barrier Magic - Shu - Rank 15" : 1105,
    "Class Barrier Magic - Shu - Rank 18" : 1106,
    "Class Barrier Magic - Shu - Rank 21" : 1107,
    "Class Barrier Magic - Shu - Rank 24" : 1108,
    "Class Barrier Magic - Shu - Rank 27" : 1109,
    "Class Barrier Magic - Shu - Rank 3" : 1110,
    "Class Barrier Magic - Shu - Rank 30" : 1111,
    "Class Barrier Magic - Shu - Rank 50" : 1112,
    "Class Barrier Magic - Shu - Rank 6" : 1113,
    "Class Barrier Magic - Shu - Rank 9" : 1114,
    # Class Barrier Magic - Zola
    "Class Barrier Magic - Zola - Rank 12" : 1115,
    "Class Barrier Magic - Zola - Rank 15" : 1116,
    "Class Barrier Magic - Zola - Rank 18" : 1117,
    "Class Barrier Magic - Zola - Rank 21" : 1118,
    "Class Barrier Magic - Zola - Rank 24" : 1119,
    "Class Barrier Magic - Zola - Rank 27" : 1120,
    "Class Barrier Magic - Zola - Rank 3" : 1121,
    "Class Barrier Magic - Zola - Rank 30" : 1122,
    "Class Barrier Magic - Zola - Rank 50" : 1123,
    "Class Barrier Magic - Zola - Rank 6" : 1124,
    "Class Barrier Magic - Zola - Rank 9" : 1125,
    # Class Black Magic - Jiro
    "Class Black Magic - Jiro - Rank 12" : 1126,
    "Class Black Magic - Jiro - Rank 16" : 1127,
    "Class Black Magic - Jiro - Rank 20" : 1128,
    "Class Black Magic - Jiro - Rank 24" : 1129,
    "Class Black Magic - Jiro - Rank 28" : 1130,
    "Class Black Magic - Jiro - Rank 32" : 1131,
    "Class Black Magic - Jiro - Rank 36" : 1132,
    "Class Black Magic - Jiro - Rank 4" : 1133,
    "Class Black Magic - Jiro - Rank 8" : 1134,
    # Class Black Magic - Kluke
    "Class Black Magic - Kluke - Rank 12" : 1135,
    "Class Black Magic - Kluke - Rank 16" : 1136,
    "Class Black Magic - Kluke - Rank 20" : 1137,
    "Class Black Magic - Kluke - Rank 24" : 1138,
    "Class Black Magic - Kluke - Rank 28" : 1139,
    "Class Black Magic - Kluke - Rank 32" : 1140,
    "Class Black Magic - Kluke - Rank 36" : 1141,
    "Class Black Magic - Kluke - Rank 4" : 1142,
    "Class Black Magic - Kluke - Rank 8" : 1143,
    # Class Black Magic - Marumaro
    "Class Black Magic - Marumaro - Rank 12" : 1144,
    "Class Black Magic - Marumaro - Rank 16" : 1145,
    "Class Black Magic - Marumaro - Rank 20" : 1146,
    "Class Black Magic - Marumaro - Rank 24" : 1147,
    "Class Black Magic - Marumaro - Rank 28" : 1148,
    "Class Black Magic - Marumaro - Rank 32" : 1149,
    "Class Black Magic - Marumaro - Rank 36" : 1150,
    "Class Black Magic - Marumaro - Rank 4" : 1151,
    "Class Black Magic - Marumaro - Rank 8" : 1152,
    # Class Black Magic - Shu
    "Class Black Magic - Shu - Rank 12" : 1153,
    "Class Black Magic - Shu - Rank 16" : 1154,
    "Class Black Magic - Shu - Rank 20" : 1155,
    "Class Black Magic - Shu - Rank 24" : 1156,
    "Class Black Magic - Shu - Rank 28" : 1157,
    "Class Black Magic - Shu - Rank 32" : 1158,
    "Class Black Magic - Shu - Rank 36" : 1159,
    "Class Black Magic - Shu - Rank 4" : 1160,
    "Class Black Magic - Shu - Rank 8" : 1161,
    # Class Black Magic - Zola
    "Class Black Magic - Zola - Rank 12" : 1162,
    "Class Black Magic - Zola - Rank 16" : 1163,
    "Class Black Magic - Zola - Rank 20" : 1164,
    "Class Black Magic - Zola - Rank 24" : 1165,
    "Class Black Magic - Zola - Rank 28" : 1166,
    "Class Black Magic - Zola - Rank 32" : 1167,
    "Class Black Magic - Zola - Rank 36" : 1168,
    "Class Black Magic - Zola - Rank 4" : 1169,
    "Class Black Magic - Zola - Rank 8" : 1170,
    # Class Generalist - Jiro
    "Class Generalist - Jiro - Rank 11" : 1171,
    "Class Generalist - Jiro - Rank 15" : 1172,
    "Class Generalist - Jiro - Rank 18" : 1173,
    "Class Generalist - Jiro - Rank 22" : 1174,
    "Class Generalist - Jiro - Rank 25" : 1175,
    "Class Generalist - Jiro - Rank 29" : 1176,
    "Class Generalist - Jiro - Rank 32" : 1177,
    "Class Generalist - Jiro - Rank 36" : 1178,
    "Class Generalist - Jiro - Rank 4" : 1179,
    "Class Generalist - Jiro - Rank 8" : 1180,
    # Class Generalist - Kluke
    "Class Generalist - Kluke - Rank 11" : 1181,
    "Class Generalist - Kluke - Rank 15" : 1182,
    "Class Generalist - Kluke - Rank 18" : 1183,
    "Class Generalist - Kluke - Rank 22" : 1184,
    "Class Generalist - Kluke - Rank 25" : 1185,
    "Class Generalist - Kluke - Rank 29" : 1186,
    "Class Generalist - Kluke - Rank 32" : 1187,
    "Class Generalist - Kluke - Rank 36" : 1188,
    "Class Generalist - Kluke - Rank 4" : 1189,
    "Class Generalist - Kluke - Rank 8" : 1190,
    # Class Generalist - Marumaro
    "Class Generalist - Marumaro - Rank 11" : 1191,
    "Class Generalist - Marumaro - Rank 15" : 1192,
    "Class Generalist - Marumaro - Rank 18" : 1193,
    "Class Generalist - Marumaro - Rank 22" : 1194,
    "Class Generalist - Marumaro - Rank 25" : 1195,
    "Class Generalist - Marumaro - Rank 29" : 1196,
    "Class Generalist - Marumaro - Rank 32" : 1197,
    "Class Generalist - Marumaro - Rank 36" : 1198,
    "Class Generalist - Marumaro - Rank 4" : 1199,
    "Class Generalist - Marumaro - Rank 8" : 1200,
    # Class Generalist - Shu
    "Class Generalist - Shu - Rank 11" : 1201,
    "Class Generalist - Shu - Rank 15" : 1202,
    "Class Generalist - Shu - Rank 18" : 1203,
    "Class Generalist - Shu - Rank 22" : 1204,
    "Class Generalist - Shu - Rank 25" : 1205,
    "Class Generalist - Shu - Rank 29" : 1206,
    "Class Generalist - Shu - Rank 32" : 1207,
    "Class Generalist - Shu - Rank 36" : 1208,
    "Class Generalist - Shu - Rank 4" : 1209,
    "Class Generalist - Shu - Rank 8" : 1210,
    # Class Generalist - Zola
    "Class Generalist - Zola - Rank 11" : 1211,
    "Class Generalist - Zola - Rank 15" : 1212,
    "Class Generalist - Zola - Rank 18" : 1213,
    "Class Generalist - Zola - Rank 22" : 1214,
    "Class Generalist - Zola - Rank 25" : 1215,
    "Class Generalist - Zola - Rank 29" : 1216,
    "Class Generalist - Zola - Rank 32" : 1217,
    "Class Generalist - Zola - Rank 36" : 1218,
    "Class Generalist - Zola - Rank 4" : 1219,
    "Class Generalist - Zola - Rank 8" : 1220,
    # Class Guardian - Jiro
    "Class Guardian - Jiro - Rank 12" : 1221,
    "Class Guardian - Jiro - Rank 15" : 1222,
    "Class Guardian - Jiro - Rank 18" : 1223,
    "Class Guardian - Jiro - Rank 21" : 1224,
    "Class Guardian - Jiro - Rank 24" : 1225,
    "Class Guardian - Jiro - Rank 27" : 1226,
    "Class Guardian - Jiro - Rank 3" : 1227,
    "Class Guardian - Jiro - Rank 30" : 1228,
    "Class Guardian - Jiro - Rank 33" : 1229,
    "Class Guardian - Jiro - Rank 6" : 1230,
    "Class Guardian - Jiro - Rank 9" : 1231,
    # Class Guardian - Kluke
    "Class Guardian - Kluke - Rank 12" : 1232,
    "Class Guardian - Kluke - Rank 15" : 1233,
    "Class Guardian - Kluke - Rank 18" : 1234,
    "Class Guardian - Kluke - Rank 21" : 1235,
    "Class Guardian - Kluke - Rank 24" : 1236,
    "Class Guardian - Kluke - Rank 27" : 1237,
    "Class Guardian - Kluke - Rank 3" : 1238,
    "Class Guardian - Kluke - Rank 30" : 1239,
    "Class Guardian - Kluke - Rank 33" : 1240,
    "Class Guardian - Kluke - Rank 6" : 1241,
    "Class Guardian - Kluke - Rank 9" : 1242,
    # Class Guardian - Marumaro
    "Class Guardian - Marumaro - Rank 12" : 1243,
    "Class Guardian - Marumaro - Rank 15" : 1244,
    "Class Guardian - Marumaro - Rank 18" : 1245,
    "Class Guardian - Marumaro - Rank 21" : 1246,
    "Class Guardian - Marumaro - Rank 24" : 1247,
    "Class Guardian - Marumaro - Rank 27" : 1248,
    "Class Guardian - Marumaro - Rank 3" : 1249,
    "Class Guardian - Marumaro - Rank 30" : 1250,
    "Class Guardian - Marumaro - Rank 33" : 1251,
    "Class Guardian - Marumaro - Rank 6" : 1252,
    "Class Guardian - Marumaro - Rank 9" : 1253,
    # Class Guardian - Shu
    "Class Guardian - Shu - Rank 12" : 1254,
    "Class Guardian - Shu - Rank 15" : 1255,
    "Class Guardian - Shu - Rank 18" : 1256,
    "Class Guardian - Shu - Rank 21" : 1257,
    "Class Guardian - Shu - Rank 24" : 1258,
    "Class Guardian - Shu - Rank 27" : 1259,
    "Class Guardian - Shu - Rank 3" : 1260,
    "Class Guardian - Shu - Rank 30" : 1261,
    "Class Guardian - Shu - Rank 33" : 1262,
    "Class Guardian - Shu - Rank 6" : 1263,
    "Class Guardian - Shu - Rank 9" : 1264,
    # Class Guardian - Zola
    "Class Guardian - Zola - Rank 12" : 1265,
    "Class Guardian - Zola - Rank 15" : 1266,
    "Class Guardian - Zola - Rank 18" : 1267,
    "Class Guardian - Zola - Rank 21" : 1268,
    "Class Guardian - Zola - Rank 24" : 1269,
    "Class Guardian - Zola - Rank 27" : 1270,
    "Class Guardian - Zola - Rank 3" : 1271,
    "Class Guardian - Zola - Rank 30" : 1272,
    "Class Guardian - Zola - Rank 33" : 1273,
    "Class Guardian - Zola - Rank 6" : 1274,
    "Class Guardian - Zola - Rank 9" : 1275,
    # Class Monk - Jiro
    "Class Monk - Jiro - Rank 10" : 1276,
    "Class Monk - Jiro - Rank 13" : 1277,
    "Class Monk - Jiro - Rank 16" : 1278,
    "Class Monk - Jiro - Rank 19" : 1279,
    "Class Monk - Jiro - Rank 22" : 1280,
    "Class Monk - Jiro - Rank 25" : 1281,
    "Class Monk - Jiro - Rank 28" : 1282,
    "Class Monk - Jiro - Rank 31" : 1283,
    "Class Monk - Jiro - Rank 4" : 1284,
    "Class Monk - Jiro - Rank 7" : 1285,
    # Class Monk - Kluke
    "Class Monk - Kluke - Rank 10" : 1286,
    "Class Monk - Kluke - Rank 13" : 1287,
    "Class Monk - Kluke - Rank 16" : 1288,
    "Class Monk - Kluke - Rank 19" : 1289,
    "Class Monk - Kluke - Rank 22" : 1290,
    "Class Monk - Kluke - Rank 25" : 1291,
    "Class Monk - Kluke - Rank 28" : 1292,
    "Class Monk - Kluke - Rank 31" : 1293,
    "Class Monk - Kluke - Rank 4" : 1294,
    "Class Monk - Kluke - Rank 7" : 1295,
    # Class Monk - Marumaro
    "Class Monk - Marumaro - Rank 10" : 1296,
    "Class Monk - Marumaro - Rank 13" : 1297,
    "Class Monk - Marumaro - Rank 16" : 1298,
    "Class Monk - Marumaro - Rank 19" : 1299,
    "Class Monk - Marumaro - Rank 22" : 1300,
    "Class Monk - Marumaro - Rank 25" : 1301,
    "Class Monk - Marumaro - Rank 28" : 1302,
    "Class Monk - Marumaro - Rank 31" : 1303,
    "Class Monk - Marumaro - Rank 4" : 1304,
    "Class Monk - Marumaro - Rank 7" : 1305,
    # Class Monk - Shu
    "Class Monk - Shu - Rank 10" : 1306,
    "Class Monk - Shu - Rank 13" : 1307,
    "Class Monk - Shu - Rank 16" : 1308,
    "Class Monk - Shu - Rank 19" : 1309,
    "Class Monk - Shu - Rank 22" : 1310,
    "Class Monk - Shu - Rank 25" : 1311,
    "Class Monk - Shu - Rank 28" : 1312,
    "Class Monk - Shu - Rank 31" : 1313,
    "Class Monk - Shu - Rank 4" : 1314,
    "Class Monk - Shu - Rank 7" : 1315,
    # Class Monk - Zola
    "Class Monk - Zola - Rank 10" : 1316,
    "Class Monk - Zola - Rank 13" : 1317,
    "Class Monk - Zola - Rank 16" : 1318,
    "Class Monk - Zola - Rank 19" : 1319,
    "Class Monk - Zola - Rank 22" : 1320,
    "Class Monk - Zola - Rank 25" : 1321,
    "Class Monk - Zola - Rank 28" : 1322,
    "Class Monk - Zola - Rank 31" : 1323,
    "Class Monk - Zola - Rank 4" : 1324,
    "Class Monk - Zola - Rank 7" : 1325,
    # Class Support Magic - Jiro
    "Class Support Magic - Jiro - Rank 11" : 1326,
    "Class Support Magic - Jiro - Rank 15" : 1327,
    "Class Support Magic - Jiro - Rank 19" : 1328,
    "Class Support Magic - Jiro - Rank 23" : 1329,
    "Class Support Magic - Jiro - Rank 27" : 1330,
    "Class Support Magic - Jiro - Rank 3" : 1331,
    "Class Support Magic - Jiro - Rank 31" : 1332,
    "Class Support Magic - Jiro - Rank 35" : 1333,
    "Class Support Magic - Jiro - Rank 7" : 1334,
    # Class Support Magic - Kluke
    "Class Support Magic - Kluke - Rank 11" : 1335,
    "Class Support Magic - Kluke - Rank 15" : 1336,
    "Class Support Magic - Kluke - Rank 19" : 1337,
    "Class Support Magic - Kluke - Rank 23" : 1338,
    "Class Support Magic - Kluke - Rank 27" : 1339,
    "Class Support Magic - Kluke - Rank 3" : 1340,
    "Class Support Magic - Kluke - Rank 31" : 1341,
    "Class Support Magic - Kluke - Rank 35" : 1342,
    "Class Support Magic - Kluke - Rank 7" : 1343,
    # Class Support Magic - Marumaro
    "Class Support Magic - Marumaro - Rank 11" : 1344,
    "Class Support Magic - Marumaro - Rank 15" : 1345,
    "Class Support Magic - Marumaro - Rank 19" : 1346,
    "Class Support Magic - Marumaro - Rank 23" : 1347,
    "Class Support Magic - Marumaro - Rank 27" : 1348,
    "Class Support Magic - Marumaro - Rank 3" : 1349,
    "Class Support Magic - Marumaro - Rank 31" : 1350,
    "Class Support Magic - Marumaro - Rank 35" : 1351,
    "Class Support Magic - Marumaro - Rank 7" : 1352,
    # Class Support Magic - Shu
    "Class Support Magic - Shu - Rank 11" : 1353,
    "Class Support Magic - Shu - Rank 15" : 1354,
    "Class Support Magic - Shu - Rank 19" : 1355,
    "Class Support Magic - Shu - Rank 23" : 1356,
    "Class Support Magic - Shu - Rank 27" : 1357,
    "Class Support Magic - Shu - Rank 3" : 1358,
    "Class Support Magic - Shu - Rank 31" : 1359,
    "Class Support Magic - Shu - Rank 35" : 1360,
    "Class Support Magic - Shu - Rank 7" : 1361,
    # Class Support Magic - Zola
    "Class Support Magic - Zola - Rank 11" : 1362,
    "Class Support Magic - Zola - Rank 15" : 1363,
    "Class Support Magic - Zola - Rank 19" : 1364,
    "Class Support Magic - Zola - Rank 23" : 1365,
    "Class Support Magic - Zola - Rank 27" : 1366,
    "Class Support Magic - Zola - Rank 3" : 1367,
    "Class Support Magic - Zola - Rank 31" : 1368,
    "Class Support Magic - Zola - Rank 35" : 1369,
    "Class Support Magic - Zola - Rank 7" : 1370,
    # Class Sword Master - Jiro
    "Class Sword Master - Jiro - Rank 11" : 1371,
    "Class Sword Master - Jiro - Rank 14" : 1372,
    "Class Sword Master - Jiro - Rank 17" : 1373,
    "Class Sword Master - Jiro - Rank 2" : 1374,
    "Class Sword Master - Jiro - Rank 20" : 1375,
    "Class Sword Master - Jiro - Rank 23" : 1376,
    "Class Sword Master - Jiro - Rank 26" : 1377,
    "Class Sword Master - Jiro - Rank 29" : 1378,
    "Class Sword Master - Jiro - Rank 32" : 1379,
    "Class Sword Master - Jiro - Rank 5" : 1380,
    "Class Sword Master - Jiro - Rank 8" : 1381,
    # Class Sword Master - Kluke
    "Class Sword Master - Kluke - Rank 11" : 1382,
    "Class Sword Master - Kluke - Rank 14" : 1383,
    "Class Sword Master - Kluke - Rank 17" : 1384,
    "Class Sword Master - Kluke - Rank 2" : 1385,
    "Class Sword Master - Kluke - Rank 20" : 1386,
    "Class Sword Master - Kluke - Rank 23" : 1387,
    "Class Sword Master - Kluke - Rank 26" : 1388,
    "Class Sword Master - Kluke - Rank 29" : 1389,
    "Class Sword Master - Kluke - Rank 32" : 1390,
    "Class Sword Master - Kluke - Rank 5" : 1391,
    "Class Sword Master - Kluke - Rank 8" : 1392,
    # Class Sword Master - Marumaro
    "Class Sword Master - Marumaro - Rank 11" : 1393,
    "Class Sword Master - Marumaro - Rank 14" : 1394,
    "Class Sword Master - Marumaro - Rank 17" : 1395,
    "Class Sword Master - Marumaro - Rank 2" : 1396,
    "Class Sword Master - Marumaro - Rank 20" : 1397,
    "Class Sword Master - Marumaro - Rank 23" : 1398,
    "Class Sword Master - Marumaro - Rank 26" : 1399,
    "Class Sword Master - Marumaro - Rank 29" : 1400,
    "Class Sword Master - Marumaro - Rank 32" : 1401,
    "Class Sword Master - Marumaro - Rank 5" : 1402,
    "Class Sword Master - Marumaro - Rank 8" : 1403,
    # Class Sword Master - Shu
    "Class Sword Master - Shu - Rank 11" : 1404,
    "Class Sword Master - Shu - Rank 14" : 1405,
    "Class Sword Master - Shu - Rank 17" : 1406,
    "Class Sword Master - Shu - Rank 2" : 1407,
    "Class Sword Master - Shu - Rank 20" : 1408,
    "Class Sword Master - Shu - Rank 23" : 1409,
    "Class Sword Master - Shu - Rank 26" : 1410,
    "Class Sword Master - Shu - Rank 29" : 1411,
    "Class Sword Master - Shu - Rank 32" : 1412,
    "Class Sword Master - Shu - Rank 5" : 1413,
    "Class Sword Master - Shu - Rank 8" : 1414,
    # Class Sword Master - Zola
    "Class Sword Master - Zola - Rank 11" : 1415,
    "Class Sword Master - Zola - Rank 14" : 1416,
    "Class Sword Master - Zola - Rank 17" : 1417,
    "Class Sword Master - Zola - Rank 2" : 1418,
    "Class Sword Master - Zola - Rank 20" : 1419,
    "Class Sword Master - Zola - Rank 23" : 1420,
    "Class Sword Master - Zola - Rank 26" : 1421,
    "Class Sword Master - Zola - Rank 29" : 1422,
    "Class Sword Master - Zola - Rank 32" : 1423,
    "Class Sword Master - Zola - Rank 5" : 1424,
    "Class Sword Master - Zola - Rank 8" : 1425,
    # Class White Magic - Jiro
    "Class White Magic - Jiro - Rank 12" : 1426,
    "Class White Magic - Jiro - Rank 15" : 1427,
    "Class White Magic - Jiro - Rank 18" : 1428,
    "Class White Magic - Jiro - Rank 21" : 1429,
    "Class White Magic - Jiro - Rank 24" : 1430,
    "Class White Magic - Jiro - Rank 27" : 1431,
    "Class White Magic - Jiro - Rank 3" : 1432,
    "Class White Magic - Jiro - Rank 30" : 1433,
    "Class White Magic - Jiro - Rank 33" : 1434,
    "Class White Magic - Jiro - Rank 6" : 1435,
    "Class White Magic - Jiro - Rank 9" : 1436,
    # Class White Magic - Kluke
    "Class White Magic - Kluke - Rank 12" : 1437,
    "Class White Magic - Kluke - Rank 15" : 1438,
    "Class White Magic - Kluke - Rank 18" : 1439,
    "Class White Magic - Kluke - Rank 21" : 1440,
    "Class White Magic - Kluke - Rank 24" : 1441,
    "Class White Magic - Kluke - Rank 27" : 1442,
    "Class White Magic - Kluke - Rank 3" : 1443,
    "Class White Magic - Kluke - Rank 30" : 1444,
    "Class White Magic - Kluke - Rank 33" : 1445,
    "Class White Magic - Kluke - Rank 6" : 1446,
    "Class White Magic - Kluke - Rank 9" : 1447,
    # Class White Magic - Marumaro
    "Class White Magic - Marumaro - Rank 12" : 1448,
    "Class White Magic - Marumaro - Rank 15" : 1449,
    "Class White Magic - Marumaro - Rank 18" : 1450,
    "Class White Magic - Marumaro - Rank 21" : 1451,
    "Class White Magic - Marumaro - Rank 24" : 1452,
    "Class White Magic - Marumaro - Rank 27" : 1453,
    "Class White Magic - Marumaro - Rank 3" : 1454,
    "Class White Magic - Marumaro - Rank 30" : 1455,
    "Class White Magic - Marumaro - Rank 33" : 1456,
    "Class White Magic - Marumaro - Rank 6" : 1457,
    "Class White Magic - Marumaro - Rank 9" : 1458,
    # Class White Magic - Shu
    "Class White Magic - Shu - Rank 12" : 1459,
    "Class White Magic - Shu - Rank 15" : 1460,
    "Class White Magic - Shu - Rank 18" : 1461,
    "Class White Magic - Shu - Rank 21" : 1462,
    "Class White Magic - Shu - Rank 24" : 1463,
    "Class White Magic - Shu - Rank 27" : 1464,
    "Class White Magic - Shu - Rank 3" : 1465,
    "Class White Magic - Shu - Rank 30" : 1466,
    "Class White Magic - Shu - Rank 33" : 1467,
    "Class White Magic - Shu - Rank 6" : 1468,
    "Class White Magic - Shu - Rank 9" : 1469,
    # Class White Magic - Zola
    "Class White Magic - Zola - Rank 12" : 1470,
    "Class White Magic - Zola - Rank 15" : 1471,
    "Class White Magic - Zola - Rank 18" : 1472,
    "Class White Magic - Zola - Rank 21" : 1473,
    "Class White Magic - Zola - Rank 24" : 1474,
    "Class White Magic - Zola - Rank 27" : 1475,
    "Class White Magic - Zola - Rank 3" : 1476,
    "Class White Magic - Zola - Rank 30" : 1477,
    "Class White Magic - Zola - Rank 33" : 1478,
    "Class White Magic - Zola - Rank 6" : 1479,
    "Class White Magic - Zola - Rank 9" : 1480,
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
        map_general_store_1f = world.get_region("General Store - 1F")
        map_flying_fortress_1f = world.get_region("Flying Fortress - 1F")
        map_elders_house = world.get_region("Elder's House")
        map_ancient_hospital_ruins_2f = world.get_region("Ancient Hospital Ruins - 2F")
        map_sheep_tribe_camp_lal_mountains = world.get_region("Sheep Tribe Camp - Lal Mountains")
        map_nenes_fortress_5f_hallway = world.get_region("Nene's Fortress - 5F Hallway")
        map_world_southern_jibral_plains = world.get_region("World - Southern Jibral Plains")
        map_sheep_tribe_camp_forest = world.get_region("Sheep Tribe Camp - Forest")
        map_ancient_hospital_ruins_3f = world.get_region("Ancient Hospital Ruins - 3F")
        map_world_mural_valley = world.get_region("World - Mural Valley")
        map_nenes_fortress_top_floor = world.get_region("Nene's Fortress - Top Floor")
        map_world_eastern_jibral_plains = world.get_region("World - Eastern Jibral Plains")
        map_world_noluta_village_west = world.get_region("World - Noluta Village - West")
        map_sea_cube_level_3 = world.get_region("Sea Cube - Level 3")
        map_nenes_fortress_4f_machine_chamber = world.get_region("Nene's Fortress - 4F Machine Chamber")
        map_rare_accessory_shop = world.get_region("Rare Accessory Shop")
        map_kelaso_village = world.get_region("Kelaso Village")
        map_inn_2f = world.get_region("Inn - 2F")
        map_lago_village = world.get_region("Lago Village")
        map_baroy_town_temple = world.get_region("Baroy Town - Temple")
        map_world_near_jibral_castle = world.get_region("World - Near Jibral Castle")
        map_cube_worlds = world.get_region("Cube Worlds")
        map_primitive_cube_controller_chamber = world.get_region("Primitive Cube - Controller Chamber")
        map_world_near_lago_village = world.get_region("World - Near Lago Village")
        map_forest_of_the_dead = world.get_region("Forest of the Dead")
        map_world_pachess_plateau = world.get_region("World - Pachess Plateau ")
        map_world_lal_highlands = world.get_region("World - Lal Highlands")
        map_world_gul_highlands = world.get_region("World - Gul Highlands")
        map_waiting_room_1f = world.get_region("Waiting Room - 1F")
        map_primitive_cube_depths = world.get_region("Primitive Cube - Depths")
        map_guest_quarters = world.get_region("Guest Quarters")
        map_young_couples_house = world.get_region("Young Couple's House")
        map_flying_fortress_engine_room_5 = world.get_region("Flying Fortress - Engine Room 5")
        map_mountain_cube = world.get_region("Mountain Cube")
        map_drill_machine_3f = world.get_region("Drill Machine - 3F")
        map_flying_fortress = world.get_region("Flying Fortress")
        map_item_shop = world.get_region("Item Shop")
        map_scholars_house = world.get_region("Scholar's House")
        map_world_giant_ice_mountains = world.get_region("World - Giant Ice Mountains")
        map_jibral_castle_town_bell_tower = world.get_region("Jibral Castle Town - Bell Tower")
        map_world_western_deserted_island = world.get_region("World - Western Deserted Island")
        map_world_southern_deserted_island = world.get_region("World - Southern Deserted Island")
        map_spell_shop = world.get_region("Spell Shop")
        map_primitive_cube_cauldron_chamber = world.get_region("Primitive Cube - Cauldron Chamber")
        map_upper_mecha_base_top_floor = world.get_region("Upper Mecha Base - Top Floor")
        map_plantlovers_house_basement = world.get_region("Plant-Lover's House - Basement")
        map_devour_village = world.get_region("Devour Village")
        map_world_western_lot_wilderness = world.get_region("World - Western Lot Wilderness ")
        map_world_southwestern_deserted_island = world.get_region("World - Southwestern Deserted Island")
        map_world_near_noluta_village = world.get_region("World - Near Noluta Village")
        map_shus_house = world.get_region("Shu's House")
        map_kitchen = world.get_region("Kitchen")
        map_lasercontrol_facility = world.get_region("Laser-Control Facility")
        map_wire_highlands = world.get_region("Wire Highlands")
        map_world_gul_mountains = world.get_region("World - Gul Mountains")
        map_jeelalas_manor = world.get_region("Jeelala's Manor")
        map_lot_wilderness_east = world.get_region("Lot Wilderness - East")
        map_nenes_fortress_2f_hallway = world.get_region("Nene's Fortress - 2F Hallway")
        map_mecha_base_2f = world.get_region("Mecha Base - 2F")
        map_spell_and_accessory_shop = world.get_region("Spell and Accessory Shop")
        map_blademasters_waiting_quarters = world.get_region("Blademasters' Waiting Quarters")
        map_talta_village_camp = world.get_region("Talta Village Camp")
        map_klukes_house_1f = world.get_region("Kluke's House - 1F")
        map_nenes_fortress_2f_storm_chamber = world.get_region("Nene's Fortress - 2F Storm Chamber")
        map_jibral_castle_basement_hallway = world.get_region("Jibral Castle - Basement Hallway")
        map_world_jibral_mountains = world.get_region("World - Jibral Mountains")
        map_drill_machine = world.get_region("Drill Machine")
        map_world_canyon_west = world.get_region("World - Canyon - West")
        map_world_near_pachess_town = world.get_region("World - Near Pachess Town")
        map_general_store = world.get_region("General Store")
        map_mechat_dock = world.get_region("Mechat Dock")
        map_world_near_slender_rock = world.get_region("World - Near Slender Rock")
        map_alumaru_village = world.get_region("Alumaru Village")
        map_road_to_jibral = world.get_region("Road to Jibral")
        map_mural_valley_west = world.get_region("Mural Valley - West")
        map_cafe_jibral = world.get_region("Cafe Jibral")
        map_world_western_jibral_plains = world.get_region("World - Western Jibral Plains")
        map_sheep_tribe_camp_wilderness = world.get_region("Sheep Tribe Camp - Wilderness")
        map_feenus_house = world.get_region("Feenu's House")
        map_world_northern_lal_mountains = world.get_region("World - Northern Lal Mountains")
        map_drill_machine_cockpit = world.get_region("Drill Machine - Cockpit")
        map_exile_forest_caverns = world.get_region("Exile Forest - Caverns")
        map_world_near_ancient_ruins_forest = world.get_region("World - Near Ancient Ruins - Forest")
        map_jibral_castle_3f_hallway = world.get_region("Jibral Castle - 3F Hallway")
        map_jibral_castle_throne_room = world.get_region("Jibral Castle - Throne Room")
        map_soldiers_waiting_quarters = world.get_region("Soldiers' Waiting Quarters")
        map_village_chiefs_house_1f = world.get_region("Village Chief's House - 1F")
        map_nenes_fortress_3f_hallway = world.get_region("Nene's Fortress - 3F Hallway")
        map_world_cliff_road = world.get_region("World - Cliff Road")
        map_flying_fortress_deck = world.get_region("Flying Fortress - Deck")
        map_eternal_engine_lab = world.get_region("Eternal Engine Lab")
        map_lot_wilderness_west = world.get_region("Lot Wilderness - West")
        map_world_near_ancient_prison = world.get_region("World - Near Ancient Prison")
        map_village_chiefs_house_basement = world.get_region("Village Chief's House - Basement")
        map_world_road_to_jibral = world.get_region("World - Road to Jibral")
        map_jibral_castle_2f_hallway = world.get_region("Jibral Castle - 2F Hallway")
        map_flying_fortress_warp_device_hall = world.get_region("Flying Fortress - Warp Device Hall")
        map_zolas_quarters = world.get_region("Zola's Quarters")
        map_baroy_town_temple_basement = world.get_region("Baroy Town - Temple Basement")
        map_world_near_exile_forest = world.get_region("World - Near Exile Forest")
        map_treasure_storehouse = world.get_region("Treasure Storehouse")
        map_shady_room = world.get_region("Shady Room")
        map_drill_machine_1f = world.get_region("Drill Machine - 1F")
        map_sea_cube_hall = world.get_region("Sea Cube - Hall")
        map_sea_cube_deepest_area = world.get_region("Sea Cube - Deepest Area")
        map_mural_town = world.get_region("Mural Town")
        map_primitive_cube_level_2 = world.get_region("Primitive Cube - Level 2")
        map_marumaros_house_1f = world.get_region("Marumaro's House - 1F")
        map_mr_bederays_house = world.get_region("Mr. Bederay's House")
        map_world_island_of_the_dead = world.get_region("World - Island of the Dead")
        map_old_ladys_house_1f = world.get_region("Old Lady's House - 1F")
        map_glass_spires = world.get_region("Glass Spires")
        map_town_hall = world.get_region("Town Hall")
        map_ancient_factory = world.get_region("Ancient Factory")
        map_world_northern_giant_ice_fields = world.get_region("World - Northern Giant Ice Fields")
        map_fushiras_workshop = world.get_region("Fushira's Workshop")
        map_jibral_castle_rooftop = world.get_region("Jibral Castle - Rooftop")
        map_bodyguards_office = world.get_region("Bodyguard's Office")
        map_flying_fortress_dock = world.get_region("Flying Fortress - Dock")
        map_underground_river = world.get_region("Underground River")
        map_tent = world.get_region("Tent")
        map_pacifists_house = world.get_region("Pacifist's House ")
        map_ancient_ruins_forest = world.get_region("Ancient Ruins - Forest")
        map_lounge = world.get_region("Lounge")
        map_kelaso_lodge = world.get_region("Kelaso Lodge")
        map_baroy_town_gate_room = world.get_region("Baroy Town - Gate Room")
        map_mecha_base_3f = world.get_region("Mecha Base - 3F")
        map_world_northern_jibral_plains = world.get_region("World - Northern Jibral Plains")
        map_world_exile_forest = world.get_region("World - Exile Forest")
        map_world_exile_forest_north = world.get_region("World - Exile Forest - North")
        map_undersea_caverns = world.get_region("Undersea Caverns")
        map_nenes_fortress_3f_moon_chamber = world.get_region("Nene's Fortress - 3F Moon Chamber")
        map_nenes_fortress_5f_servant_chamber = world.get_region("Nene's Fortress - 5F Servant Chamber")
        map_jiros_house_1f = world.get_region("Jiro's House - 1F")
        map_downloadable_content_map = world.get_region("Downloadable Content Map")
        map_flying_fortress_2f = world.get_region("Flying Fortress - 2F")
        map_jiros_house_2f = world.get_region("Jiro's House - 2F")
        map_control_room = world.get_region("Control Room")
        map_talta_village = world.get_region("Talta Village")
        map_item_and_accessory_shop = world.get_region("Item and Accessory Shop")
        map_drill_machine_2f = world.get_region("Drill Machine - 2F")
        map_big_familys_house = world.get_region("Big Family's House")
        map_world_devour_forest = world.get_region("World - Devour Forest")
        map_world_southern_giant_ice_fields = world.get_region("World - Southern Giant Ice Fields")
        map_small_house = world.get_region("Small House")
        map_world_great_desert = world.get_region("World - Great Desert")
        map_world_sea = world.get_region("World - Sea")
        map_noluta_village = world.get_region("Noluta Village")
        map_world_eastern_lot_wilderness = world.get_region("World - Eastern Lot Wilderness ")
        map_pachess_town_underground = world.get_region("Pachess Town - Underground")
        map_kelaso_village_underground = world.get_region("Kelaso Village - Underground")
        map_old_ladys_house_2f = world.get_region("Old Lady's House - 2F")
        map_nenes_fortress_1f_hallway = world.get_region("Nene's Fortress - 1F Hallway")
        map_sea_cube_level_2 = world.get_region("Sea Cube - Level 2")
        map_primitive_cube = world.get_region("Primitive Cube")
        map_treasure_storehouse_1b = world.get_region("Treasure Storehouse - 1B")
        map_village_cube = world.get_region("Village Cube")
        map_world_southern_lal_mountains = world.get_region("World - Southern Lal Mountains")
        map_world_near_alumaru_village = world.get_region("World - Near Alumaru Village")
        map_world_giant_snow_fields = world.get_region("World - Giant Snow Fields")
        map_devour_forest = world.get_region("Devour Forest")
        map_inn = world.get_region("Inn")
        map_world_near_kelaso_village = world.get_region("World - Near Kelaso Village")
        map_maintenance_room = world.get_region("Maintenance Room")
        map_world_wire_highlands = world.get_region("World - Wire Highlands")
        map_upper_mecha_base_2f = world.get_region("Upper Mecha Base - 2F")
        map_world_heavy_snow_mountains = world.get_region("World - Heavy Snow Mountains")
        map_ancient_hospital_ruins_entrance = world.get_region("Ancient Hospital Ruins - Entrance")
        map_flying_fortress_center_shaft = world.get_region("Flying Fortress - Center Shaft")
        map_exile_forest = world.get_region("Exile Forest")
        map_frados_house = world.get_region("Frado's House")
        map_accessory_shop = world.get_region("Accessory Shop")
        map_world_wetlands = world.get_region("World - Wetlands")
        map_private_house_village_outskirts = world.get_region("Private House - Village Outskirts")
        map_mecha_base_1f = world.get_region("Mecha Base - 1F")
        map_world_near_devour_village = world.get_region("World - Near Devour Village")
        map_nenes_fortress_4f_hallway = world.get_region("Nene's Fortress - 4F Hallway")
        map_house_by_general_store = world.get_region("House by General Store")
        map_inn_1f = world.get_region("Inn - 1F")
        map_marumaros_house_basement = world.get_region("Marumaro's House - Basement")
        map_private_house = world.get_region("Private House")
        map_world_coastal_road = world.get_region("World - Coastal Road")
        map_jibral_castle_inner_courtyard = world.get_region("Jibral Castle - Inner Courtyard ")
        map_mecha_robo_cube = world.get_region("Mecha Robo Cube")
        map_gul_mountains = world.get_region("Gul Mountains")
        map_mural_valley_east = world.get_region("Mural Valley - East")
        map_world_lago_village_south = world.get_region("World - Lago Village - South")
        map_treasure_storehouse_2b = world.get_region("Treasure Storehouse - 2B")
        map_sea_cube_level_1 = world.get_region("Sea Cube - Level 1")
        map_world_eastern_deserted_island = world.get_region("World - Eastern Deserted Island")
        map_ancient_hospital_ruins_hall = world.get_region("Ancient Hospital Ruins - Hall")
        map_upper_mecha_base_1f = world.get_region("Upper Mecha Base - 1F")
        map_upper_mecha_base_4f = world.get_region("Upper Mecha Base - 4F")
        map_nenes_fortress_1f_sand_chamber = world.get_region("Nene's Fortress - 1F Sand Chamber")
        map_world_jibral_highlands = world.get_region("World - Jibral Highlands")
        map_head_doctors_room = world.get_region("Head Doctor's Room")
        map_mecha_base_4f = world.get_region("Mecha Base - 4F")
        map_primitive_cube_sanctuary_chamber = world.get_region("Primitive Cube - Sanctuary Chamber")
        map_ancient_hospital_ruins_urn_room = world.get_region("Ancient Hospital Ruins - Urn Room")
        map_klukes_house_2f = world.get_region("Kluke's House - 2F")
        map_world_near_talta_village = world.get_region("World - Near Talta Village")
        map_nenes_fortress_pit = world.get_region("Nene's Fortress - Pit")
        map_house_near_temple = world.get_region("House Near Temple")
        map_large_familys_house = world.get_region("Large Family's House")
        map_mechat_crash_site = world.get_region("Mechat Crash Site")
        map_upper_mecha_base_3f = world.get_region("Upper Mecha Base - 3F")
        map_primitive_cube_level_1 = world.get_region("Primitive Cube - Level 1")
        map_kings_quarters = world.get_region("King's Quarters")
        map_world_laser_field = world.get_region("World - Laser Field")
        map_mechat_lab = world.get_region("Mechat Lab")
        map_laser_field = world.get_region("Laser Field")
        map_ancient_prison_moat = world.get_region("Ancient Prison - Moat")
        map_aurora_ruins = world.get_region("Aurora Ruins")
        map_shop = world.get_region("Shop")
        map_ancient_hospital_ruins_1f = world.get_region("Ancient Hospital Ruins - 1F")
        map_castle_cube = world.get_region("Castle Cube")
        map_world_canyon_east = world.get_region("World - Canyon - East")
        map_mecha_base_top_floor = world.get_region("Mecha Base - Top Floor")
        map_giant_snow_fields = world.get_region("Giant Snow Fields")
        map_ancient_ruins_caverns = world.get_region("Ancient Ruins - Caverns")
        map_jibral_castle_town_castle_gate = world.get_region("Jibral Castle Town - Castle Gate")
        map_senior_ministers_hall = world.get_region("Senior Minister's Hall")
        map_general_store_2f = world.get_region("General Store - 2F")
        map_farmers_house = world.get_region("Farmer's House")
        map_item_merchants_tent = world.get_region("Item Merchant's Tent")
        map_pachess_town = world.get_region("Pachess Town")
        map_vase_workshop = world.get_region("Vase Workshop")
        map_world_near_aurora_ruins = world.get_region("World - Near Aurora Ruins")
        map_jiros_family_tent = world.get_region("Jiro's Family Tent")
        map_rebuilding_garage = world.get_region("Rebuilding Garage")
        map_baroy_town = world.get_region("Baroy Town")
        map_world_mechat_dock = world.get_region("World - Mechat Dock")
        map_world_near_mechat_crash_site = world.get_region("World - Near Mechat Crash Site")
        map_waiting_room_2f = world.get_region("Waiting Room - 2F")
        map_minister_of_states_hall = world.get_region("Minister of State's Hall")
        map_house_by_the_fountain = world.get_region("House by the Fountain")
        map_old_mans_house = world.get_region("Old Man's House")
        map_jibral_castle_town = world.get_region("Jibral Castle Town")
        map_plantlovers_house_1f = world.get_region("Plant-Lover's House - 1F")
        map_world_talta_mountains = world.get_region("World - Talta Mountains")
        map_surasuras_friends_house = world.get_region("Sura-Sura's Friend's House")
        map_jibral_castle_1f_great_hall = world.get_region("Jibral Castle - 1F Great Hall")

        map_ancient_ruins_caverns.add_locations(get_location_names_with_ids([
            "Ancient Ruins - Caverns Chest ID #1",
            "Ancient Ruins - Caverns Chest ID #1100",
            "Ancient Ruins - Caverns Chest ID #1101",
            "Ancient Ruins - Caverns Chest ID #1102",
            "Ancient Ruins - Caverns Chest ID #2",
            "Ancient Ruins - Caverns Chest ID #3",
            "Ancient Ruins - Caverns Chest ID #5",
            "Ancient Ruins - Caverns Chest ID #6",
            "Ancient Ruins - Caverns Chest ID #7",
            "Ancient Ruins - Caverns Chest ID #8",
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
            "Lot Wilderness - East Chest ID #16",
            "Lot Wilderness - East Chest ID #19",
            "Lot Wilderness - East Chest ID #20",
            "Lot Wilderness - East Chest ID #21",
            "Lot Wilderness - East Chest ID #22",
            "Lot Wilderness - East Chest ID #23",
            "Lot Wilderness - East Chest ID #24",
            "Lot Wilderness - East Chest ID #25",
            "Lot Wilderness - East Chest ID #26",
            "Lot Wilderness - East Chest ID #27",
            "Lot Wilderness - East Chest ID #28",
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
            "Lot Wilderness - West Chest ID #38",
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
            "Ancient Hospital Ruins - 1F Chest ID #58",
            "Ancient Hospital Ruins - 1F Chest ID #59",
            "Ancient Hospital Ruins - 1F Chest ID #60",
            "Ancient Hospital Ruins - 1F Chest ID #61",
            "Ancient Hospital Ruins - 1F Chest ID #62",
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
            "Ancient Hospital Ruins - 2F Chest ID #73",
            "Ancient Hospital Ruins - 2F Chest ID #74",
        ]))
        map_head_doctors_room.add_locations(get_location_names_with_ids([
            "Head Doctor's Room Chest ID #1089",
            "Head Doctor's Room Chest ID #1090",
            "Head Doctor's Room Chest ID #1091",
            "Head Doctor's Room Chest ID #75",
            "Head Doctor's Room Chest ID #76",
            "Head Doctor's Room Chest ID #77",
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
        map_ancient_hospital_ruins_urn_room.add_locations(get_location_names_with_ids([
            "Ancient Hospital Ruins - Urn Room Chest ID #92",
            "Ancient Hospital Ruins - Urn Room Chest ID #93",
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
            "Forest of the Dead Chest ID #136",
            "Forest of the Dead Chest ID #138",
            "Forest of the Dead Chest ID #139",
            "Forest of the Dead Chest ID #141",
            "Forest of the Dead Chest ID #143",
            "Forest of the Dead Chest ID #145",
            "Forest of the Dead Chest ID #146",
        ]))
        map_gul_mountains.add_locations(get_location_names_with_ids([
            "Gul Mountains Chest ID #147",
            "Gul Mountains Chest ID #148",
            "Gul Mountains Chest ID #149",
            "Gul Mountains Chest ID #150",
            "Gul Mountains Chest ID #151",
            "Gul Mountains Chest ID #153",
            "Gul Mountains Chest ID #154",
            "Gul Mountains Chest ID #155",
            "Gul Mountains Chest ID #156",
            "Gul Mountains Chest ID #157",
            "Gul Mountains Chest ID #158",
            "Gul Mountains Chest ID #159",
            "Gul Mountains Chest ID #160",
            "Gul Mountains Chest ID #162",
            "Gul Mountains Chest ID #163",
            "Gul Mountains Chest ID #164",
            "Gul Mountains Chest ID #166",
            "Gul Mountains Chest ID #167",
            "Gul Mountains Chest ID #168",
            "Gul Mountains Chest ID #169",
            "Gul Mountains Chest ID #171",
            "Gul Mountains Chest ID #172",
            "Gul Mountains Chest ID #173",
        ]))
        map_mural_valley_west.add_locations(get_location_names_with_ids([
            "Mural Valley - West Chest ID #174",
            "Mural Valley - West Chest ID #175",
            "Mural Valley - West Chest ID #176",
            "Mural Valley - West Chest ID #178",
            "Mural Valley - West Chest ID #179",
            "Mural Valley - West Chest ID #182",
            "Mural Valley - West Chest ID #184",
            "Mural Valley - West Chest ID #185",
            "Mural Valley - West Chest ID #186",
            "Mural Valley - West Chest ID #187",
            "Mural Valley - West Chest ID #188",
            "Mural Valley - West Chest ID #190",
            "Mural Valley - West Chest ID #192",
            "Mural Valley - West Chest ID #194",
            "Mural Valley - West Chest ID #195",
            "Mural Valley - West Chest ID #196",
            "Mural Valley - West Chest ID #197",
            "Mural Valley - West Chest ID #198",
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
            "Mural Valley - East Chest ID #223",
            "Mural Valley - East Chest ID #225",
            "Mural Valley - East Chest ID #227",
            "Mural Valley - East Chest ID #229",
            "Mural Valley - East Chest ID #231",
            "Mural Valley - East Chest ID #232",
        ]))
        map_road_to_jibral.add_locations(get_location_names_with_ids([
            "Road to Jibral Chest ID #233",
            "Road to Jibral Chest ID #234",
        ]))
        map_flying_fortress_1f.add_locations(get_location_names_with_ids([
            "Flying Fortress - 1F Chest ID #235",
            "Flying Fortress - 1F Chest ID #237",
            "Flying Fortress - 1F Chest ID #238",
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
            "Flying Fortress - 2F Chest ID #249",
            "Flying Fortress - 2F Chest ID #250",
            "Flying Fortress - 2F Chest ID #251",
            "Flying Fortress - 2F Chest ID #252",
            "Flying Fortress - 2F Chest ID #254",
            "Flying Fortress - 2F Chest ID #255",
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
            "Laser Field Chest ID #274",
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
            "Ancient Ruins - Forest Chest ID #389",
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
        map_sea_cube_level_3.add_locations(get_location_names_with_ids([
            "Sea Cube - Level 3 Chest ID #404",
            "Sea Cube - Level 3 Chest ID #405",
            "Sea Cube - Level 3 Chest ID #406",
            "Sea Cube - Level 3 Chest ID #407",
        ]))
        map_sea_cube_deepest_area.add_locations(get_location_names_with_ids([
            "Sea Cube - Deepest Area Chest ID #408",
            "Sea Cube - Deepest Area Chest ID #409",
            "Sea Cube - Deepest Area Chest ID #412",
            "Sea Cube - Deepest Area Chest ID #413",
            "Sea Cube - Deepest Area Chest ID #414",
            "Sea Cube - Deepest Area Chest ID #415",
        ]))
        map_sea_cube_hall.add_locations(get_location_names_with_ids([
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
            "Aurora Ruins Chest ID #498",
            "Aurora Ruins Chest ID #499",
        ]))
        map_exile_forest_caverns.add_locations(get_location_names_with_ids([
            "Exile Forest - Caverns Chest ID #500",
            "Exile Forest - Caverns Chest ID #501",
            "Exile Forest - Caverns Chest ID #502",
        ]))
        map_treasure_storehouse_1b.add_locations(get_location_names_with_ids([
            "Treasure Storehouse - 1B Chest ID #503",
            "Treasure Storehouse - 1B Chest ID #504",
            "Treasure Storehouse - 1B Chest ID #505",
            "Treasure Storehouse - 1B Chest ID #506",
            "Treasure Storehouse - 1B Chest ID #507",
        ]))
        map_treasure_storehouse_2b.add_locations(get_location_names_with_ids([
            "Treasure Storehouse - 2B Chest ID #521",
            "Treasure Storehouse - 2B Chest ID #522",
            "Treasure Storehouse - 2B Chest ID #523",
            "Treasure Storehouse - 2B Chest ID #524",
        ]))
        map_treasure_storehouse.add_locations(get_location_names_with_ids([
            "Treasure Storehouse Chest ID #526",
            "Treasure Storehouse Chest ID #527",
            "Treasure Storehouse Chest ID #528",
            "Treasure Storehouse Chest ID #530",
            "Treasure Storehouse Chest ID #531",
            "Treasure Storehouse Chest ID #532",
            "Treasure Storehouse Chest ID #533",
        ]))
        map_village_chiefs_house_basement.add_locations(get_location_names_with_ids([
            "Village Chief's House - Basement Chest ID #577",
        ]))
        map_old_mans_house.add_locations(get_location_names_with_ids([
            "Old Man's House Chest ID #1065",
            "Old Man's House Chest ID #1066",
            "Old Man's House Chest ID #1067",
            "Old Man's House Chest ID #1068",
            "Old Man's House Chest ID #986",
        ]))
        map_plantlovers_house_1f.add_locations(get_location_names_with_ids([
            "Plant-Lover's House - 1F Chest ID #985",
            "Plant-Lover's House - 1F Chest ID #987",
            "Plant-Lover's House - 1F Chest ID #988",
            "Plant-Lover's House - 1F Chest ID #989",
        ]))
        map_town_hall.add_locations(get_location_names_with_ids([
            "Town Hall Chest ID #570",
            "Town Hall Chest ID #571",
            "Town Hall Chest ID #578",
            "Town Hall Chest ID #984",
        ]))
        map_marumaros_house_1f.add_locations(get_location_names_with_ids([
            "Marumaro's House - 1F Chest ID #990",
            "Marumaro's House - 1F Chest ID #991",
        ]))
        map_private_house.add_locations(get_location_names_with_ids([
            "Private House Chest ID #1058",
            "Private House Chest ID #1059",
            "Private House Chest ID #1060",
            "Private House Chest ID #1061",
            "Private House Chest ID #992",
        ]))
        map_shus_house.add_locations(get_location_names_with_ids([
            "Shu's House Chest ID #993",
            "Shu's House Chest ID #994",
        ]))
        map_jiros_house_1f.add_locations(get_location_names_with_ids([
            "Jiro's House - 1F Chest ID #587",
            "Jiro's House - 1F Chest ID #995",
        ]))
        map_jiros_house_2f.add_locations(get_location_names_with_ids([
            "Jiro's House - 2F Chest ID #996",
        ]))
        map_klukes_house_1f.add_locations(get_location_names_with_ids([
            "Kluke's House - 1F Chest ID #589",
        ]))
        map_item_shop.add_locations(get_location_names_with_ids([
            "Item Shop Chest ID #1000",
            "Item Shop Chest ID #1071",
            "Item Shop Chest ID #585",
            "Item Shop Chest ID #670",
            "Item Shop Chest ID #735",
            "Item Shop Chest ID #750",
            "Item Shop Chest ID #998",
            "Item Shop Chest ID #999",
        ]))
        map_shady_room.add_locations(get_location_names_with_ids([
            "Shady Room Chest ID #1014",
            "Shady Room Chest ID #1015",
            "Shady Room Chest ID #630",
            "Shady Room Chest ID #631",
            "Shady Room Chest ID #632",
            "Shady Room Chest ID #633",
            "Shady Room Chest ID #634",
        ]))
        map_house_by_the_fountain.add_locations(get_location_names_with_ids([
            "House by the Fountain Chest ID #1016",
            "House by the Fountain Chest ID #1017",
            "House by the Fountain Chest ID #1018",
            "House by the Fountain Chest ID #1087",
            "House by the Fountain Chest ID #672",
        ]))
        map_bodyguards_office.add_locations(get_location_names_with_ids([
            "Bodyguard's Office Chest ID #1019",
            "Bodyguard's Office Chest ID #635",
            "Bodyguard's Office Chest ID #678",
        ]))
        map_vase_workshop.add_locations(get_location_names_with_ids([
            "Vase Workshop Chest ID #679",
        ]))
        map_spell_and_accessory_shop.add_locations(get_location_names_with_ids([
            "Spell and Accessory Shop Chest ID #1072",
            "Spell and Accessory Shop Chest ID #1073",
            "Spell and Accessory Shop Chest ID #668",
            "Spell and Accessory Shop Chest ID #669",
        ]))
        map_inn_1f.add_locations(get_location_names_with_ids([
            "Inn - 1F Chest ID #1021",
            "Inn - 1F Chest ID #1022",
            "Inn - 1F Chest ID #636",
        ]))
        map_inn_2f.add_locations(get_location_names_with_ids([
            "Inn - 2F Chest ID #1023",
            "Inn - 2F Chest ID #1024",
            "Inn - 2F Chest ID #1039",
            "Inn - 2F Chest ID #1040",
            "Inn - 2F Chest ID #1041",
            "Inn - 2F Chest ID #1042",
            "Inn - 2F Chest ID #1084",
            "Inn - 2F Chest ID #1085",
            "Inn - 2F Chest ID #1086",
            "Inn - 2F Chest ID #637",
            "Inn - 2F Chest ID #638",
            "Inn - 2F Chest ID #685",
        ]))
        map_cafe_jibral.add_locations(get_location_names_with_ids([
            "Cafe Jibral Chest ID #1112",
            "Cafe Jibral Chest ID #665",
            "Cafe Jibral Chest ID #666",
            "Cafe Jibral Chest ID #667",
        ]))
        map_kitchen.add_locations(get_location_names_with_ids([
            "Kitchen Chest ID #650",
        ]))
        map_guest_quarters.add_locations(get_location_names_with_ids([
            "Guest Quarters Chest ID #1002",
            "Guest Quarters Chest ID #1003",
            "Guest Quarters Chest ID #1004",
            "Guest Quarters Chest ID #1005",
            "Guest Quarters Chest ID #1006",
        ]))
        map_blademasters_waiting_quarters.add_locations(get_location_names_with_ids([
            "Blademasters' Waiting Quarters Chest ID #1007",
            "Blademasters' Waiting Quarters Chest ID #1008",
            "Blademasters' Waiting Quarters Chest ID #651",
        ]))
        map_minister_of_states_hall.add_locations(get_location_names_with_ids([
            "Minister of State's Hall Chest ID #652",
        ]))
        map_senior_ministers_hall.add_locations(get_location_names_with_ids([
            "Senior Minister's Hall Chest ID #641",
            "Senior Minister's Hall Chest ID #642",
            "Senior Minister's Hall Chest ID #649",
        ]))
        map_zolas_quarters.add_locations(get_location_names_with_ids([
            "Zola's Quarters Chest ID #1009",
            "Zola's Quarters Chest ID #1010",
            "Zola's Quarters Chest ID #654",
        ]))
        map_kings_quarters.add_locations(get_location_names_with_ids([
            "King's Quarters Chest ID #653",
        ]))
        map_soldiers_waiting_quarters.add_locations(get_location_names_with_ids([
            "Soldiers' Waiting Quarters Chest ID #1011",
            "Soldiers' Waiting Quarters Chest ID #1012",
            "Soldiers' Waiting Quarters Chest ID #1013",
            "Soldiers' Waiting Quarters Chest ID #655",
            "Soldiers' Waiting Quarters Chest ID #656",
        ]))
        map_eternal_engine_lab.add_locations(get_location_names_with_ids([
            "Eternal Engine Lab Chest ID #643",
        ]))
        map_lounge.add_locations(get_location_names_with_ids([
            "Lounge Chest ID #646",
        ]))
        map_surasuras_friends_house.add_locations(get_location_names_with_ids([
            "Sura-Sura's Friend's House Chest ID #1025",
            "Sura-Sura's Friend's House Chest ID #1026",
            "Sura-Sura's Friend's House Chest ID #1027",
            "Sura-Sura's Friend's House Chest ID #1028",
        ]))
        map_scholars_house.add_locations(get_location_names_with_ids([
            "Scholar's House Chest ID #1083",
        ]))
        map_waiting_room_1f.add_locations(get_location_names_with_ids([
            "Waiting Room - 1F Chest ID #1029",
            "Waiting Room - 1F Chest ID #1030",
            "Waiting Room - 1F Chest ID #705",
        ]))
        map_waiting_room_2f.add_locations(get_location_names_with_ids([
            "Waiting Room - 2F Chest ID #1031",
        ]))
        map_house_near_temple.add_locations(get_location_names_with_ids([
            "House Near Temple Chest ID #1032",
            "House Near Temple Chest ID #1033",
            "House Near Temple Chest ID #704",
        ]))
        map_house_by_general_store.add_locations(get_location_names_with_ids([
            "House by General Store Chest ID #1034",
            "House by General Store Chest ID #1035",
            "House by General Store Chest ID #706",
        ]))
        map_rebuilding_garage.add_locations(get_location_names_with_ids([
            "Rebuilding Garage Chest ID #1036",
            "Rebuilding Garage Chest ID #1037",
            "Rebuilding Garage Chest ID #1038",
            "Rebuilding Garage Chest ID #708",
        ]))
        map_maintenance_room.add_locations(get_location_names_with_ids([
            "Maintenance Room Chest ID #707",
        ]))
        map_control_room.add_locations(get_location_names_with_ids([
            "Control Room Chest ID #710",
        ]))
        map_pacifists_house.add_locations(get_location_names_with_ids([
            "Pacifist's House  Chest ID #1043",
        ]))
        map_mr_bederays_house.add_locations(get_location_names_with_ids([
            "Mr. Bederay's House Chest ID #1044",
        ]))
        map_large_familys_house.add_locations(get_location_names_with_ids([
            "Large Family's House Chest ID #1045",
            "Large Family's House Chest ID #1046",
        ]))
        map_inn.add_locations(get_location_names_with_ids([
            "Inn Chest ID #1000",
            "Inn Chest ID #1047",
            "Inn Chest ID #1048",
            "Inn Chest ID #1049",
            "Inn Chest ID #1056",
            "Inn Chest ID #1057",
            "Inn Chest ID #1070",
            "Inn Chest ID #1076",
            "Inn Chest ID #1077",
            "Inn Chest ID #1078",
            "Inn Chest ID #1079",
            "Inn Chest ID #1080",
            "Inn Chest ID #1082",
            "Inn Chest ID #584",
            "Inn Chest ID #585",
            "Inn Chest ID #998",
            "Inn Chest ID #999",
        ]))
        map_elders_house.add_locations(get_location_names_with_ids([
            "Elder's House Chest ID #1050",
            "Elder's House Chest ID #1051",
        ]))
        map_old_ladys_house_1f.add_locations(get_location_names_with_ids([
            "Old Lady's House - 1F Chest ID #1052",
            "Old Lady's House - 1F Chest ID #1053",
        ]))
        map_old_ladys_house_2f.add_locations(get_location_names_with_ids([
            "Old Lady's House - 2F Chest ID #1054",
            "Old Lady's House - 2F Chest ID #1055",
        ]))
        map_private_house_village_outskirts.add_locations(get_location_names_with_ids([
            "Private House - Village Outskirts Chest ID #1062",
            "Private House - Village Outskirts Chest ID #1063",
            "Private House - Village Outskirts Chest ID #1064",
            "Private House - Village Outskirts Chest ID #733",
        ]))
        map_frados_house.add_locations(get_location_names_with_ids([
            "Frado's House Chest ID #1069",
        ]))
        map_feenus_house.add_locations(get_location_names_with_ids([
            "Feenu's House Chest ID #1074",
            "Feenu's House Chest ID #1075",
        ]))
        map_kelaso_lodge.add_locations(get_location_names_with_ids([
            "Kelaso Lodge Chest ID #768",
        ]))
        map_big_familys_house.add_locations(get_location_names_with_ids([
            "Big Family's House Chest ID #1045",
            "Big Family's House Chest ID #1046",
        ]))
        map_talta_village.add_locations(get_location_names_with_ids([
            "Talta Village Chest ID #1110",
            "Talta Village Chest ID #1111",
            "Talta Village Chest ID #550",
            "Talta Village Chest ID #585",
            "Talta Village Chest ID #586",
            "Talta Village Chest ID #591",
            "Talta Village Chest ID #592",
            "Talta Village Chest ID #593",
            "Talta Village Chest ID #594",
            "Talta Village Chest ID #595",
            "Talta Village Chest ID #596",
            "Talta Village Chest ID #736",
            "Talta Village Chest ID #737",
            "Talta Village Chest ID #738",
            "Talta Village Chest ID #740",
            "Talta Village Chest ID #741",
            "Talta Village Chest ID #742",
            "Talta Village Chest ID #743",
        ]))
        map_sheep_tribe_camp_wilderness.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Wilderness Chest ID #557",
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
            "Lago Village Chest ID #582",
        ]))
        map_sheep_tribe_camp_forest.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Forest Chest ID #572",
            "Sheep Tribe Camp - Forest Chest ID #573",
            "Sheep Tribe Camp - Forest Chest ID #574",
            "Sheep Tribe Camp - Forest Chest ID #575",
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
            "Mural Town Chest ID #600",
            "Mural Town Chest ID #601",
            "Mural Town Chest ID #602",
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
        map_jibral_castle_town_bell_tower.add_locations(get_location_names_with_ids([
            "Jibral Castle Town - Bell Tower Chest ID #626",
            "Jibral Castle Town - Bell Tower Chest ID #675",
        ]))
        map_jibral_castle_town.add_locations(get_location_names_with_ids([
            "Jibral Castle Town Chest ID #627",
            "Jibral Castle Town Chest ID #628",
            "Jibral Castle Town Chest ID #657",
            "Jibral Castle Town Chest ID #658",
            "Jibral Castle Town Chest ID #659",
            "Jibral Castle Town Chest ID #660",
            "Jibral Castle Town Chest ID #662",
            "Jibral Castle Town Chest ID #677",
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
            "Jibral Castle - Inner Courtyard  Chest ID #644",
            "Jibral Castle - Inner Courtyard  Chest ID #645",
        ]))
        map_alumaru_village.add_locations(get_location_names_with_ids([
            "Alumaru Village Chest ID #688",
            "Alumaru Village Chest ID #689",
            "Alumaru Village Chest ID #690",
            "Alumaru Village Chest ID #691",
            "Alumaru Village Chest ID #692",
            "Alumaru Village Chest ID #693",
            "Alumaru Village Chest ID #694",
            "Alumaru Village Chest ID #695",
        ]))
        map_baroy_town.add_locations(get_location_names_with_ids([
            "Baroy Town Chest ID #696",
            "Baroy Town Chest ID #709",
        ]))
        map_baroy_town_gate_room.add_locations(get_location_names_with_ids([
            "Baroy Town - Gate Room Chest ID #701",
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
            "Devour Village Chest ID #725",
            "Devour Village Chest ID #726",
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
            "Mecha Robo Cube Chest ID #769",
            "Mecha Robo Cube Chest ID #772",
            "Mecha Robo Cube Chest ID #773",
            "Mecha Robo Cube Chest ID #774",
            "Mecha Robo Cube Chest ID #775",
            "Mecha Robo Cube Chest ID #776",
            "Mecha Robo Cube Chest ID #777",
            "Mecha Robo Cube Chest ID #778",
            "Mecha Robo Cube Chest ID #779",
            "Mecha Robo Cube Chest ID #780",
        ]))
        map_sheep_tribe_camp_lal_mountains.add_locations(get_location_names_with_ids([
            "Sheep Tribe Camp - Lal Mountains Chest ID #1092",
            "Sheep Tribe Camp - Lal Mountains Chest ID #1093",
            "Sheep Tribe Camp - Lal Mountains Chest ID #1094",
            "Sheep Tribe Camp - Lal Mountains Chest ID #1095",
            "Sheep Tribe Camp - Lal Mountains Chest ID #1096",
            "Sheep Tribe Camp - Lal Mountains Chest ID #1097",
            "Sheep Tribe Camp - Lal Mountains Chest ID #1098",
            "Sheep Tribe Camp - Lal Mountains Chest ID #755",
            "Sheep Tribe Camp - Lal Mountains Chest ID #756",
            "Sheep Tribe Camp - Lal Mountains Chest ID #757",
            "Sheep Tribe Camp - Lal Mountains Chest ID #758",
            "Sheep Tribe Camp - Lal Mountains Chest ID #759",
            "Sheep Tribe Camp - Lal Mountains Chest ID #760",
            "Sheep Tribe Camp - Lal Mountains Chest ID #761",
            "Sheep Tribe Camp - Lal Mountains Chest ID #762",
        ]))
        map_jibral_castle_1f_great_hall.add_locations(get_location_names_with_ids([
            "Jibral Castle - 1F Great Hall Chest ID #1001",
            "Jibral Castle - 1F Great Hall Chest ID #680",
            "Jibral Castle - 1F Great Hall Chest ID #681",
            "Jibral Castle - 1F Great Hall Chest ID #682",
        ]))
        map_world_southern_giant_ice_fields.add_locations(get_location_names_with_ids([
            "World Map Chest ID #930",
            "World Map Chest ID #931",
            "World Map Chest ID #932",
            "World Map Chest ID #933",
            "World Map Chest ID #934",
            "World Map Chest ID #935",
            "World Map Chest ID #936",
            "World Map Chest ID #937",
            "World Map Chest ID #938",
            "World Map Chest ID #939",
            "World Map Chest ID #940",
            "World Map Chest ID #941",
        ]))
        map_world_near_alumaru_village.add_locations(get_location_names_with_ids([
            "World Map Chest ID #897",
        ]))
        map_world_near_mechat_crash_site.add_locations(get_location_names_with_ids([
            "World Map Chest ID #850",
            "World Map Chest ID #851",
            "World Map Chest ID #852",
        ]))
        map_world_western_jibral_plains.add_locations(get_location_names_with_ids([
            "World Map Chest ID #883",
            "World Map Chest ID #884",
            "World Map Chest ID #885",
            "World Map Chest ID #886",
        ]))
        map_world_gul_mountains.add_locations(get_location_names_with_ids([
            "World Map Chest ID #876",
            "World Map Chest ID #877",
        ]))
        map_world_northern_lal_mountains.add_locations(get_location_names_with_ids([
            "World Map Chest ID #958",
            "World Map Chest ID #959",
        ]))
        map_world_coastal_road.add_locations(get_location_names_with_ids([
            "World Map Chest ID #879",
            "World Map Chest ID #881",
        ]))
        map_world_near_devour_village.add_locations(get_location_names_with_ids([
            "World Map Chest ID #944",
        ]))
        map_world_eastern_deserted_island.add_locations(get_location_names_with_ids([
            "World Map Chest ID #973",
            "World Map Chest ID #974",
        ]))
        map_world_near_exile_forest.add_locations(get_location_names_with_ids([
            "World Map Chest ID #891",
            "World Map Chest ID #892",
            "World Map Chest ID #895",
            "World Map Chest ID #896",
        ]))
        map_world_near_talta_village.add_locations(get_location_names_with_ids([
            "World Map Chest ID #878",
            "World Map Chest ID #880",
        ]))
        map_world_wire_highlands.add_locations(get_location_names_with_ids([
            "World Map Chest ID #903",
            "World Map Chest ID #904",
            "World Map Chest ID #905",
        ]))
        map_world_northern_giant_ice_fields.add_locations(get_location_names_with_ids([
            "World Map Chest ID #921",
            "World Map Chest ID #922",
            "World Map Chest ID #923",
            "World Map Chest ID #924",
            "World Map Chest ID #925",
            "World Map Chest ID #926",
            "World Map Chest ID #927",
            "World Map Chest ID #928",
            "World Map Chest ID #929",
        ]))
        map_world_lago_village_south.add_locations(get_location_names_with_ids([
            "World Map Chest ID #863",
        ]))
        map_world_northern_jibral_plains.add_locations(get_location_names_with_ids([
            "World Map Chest ID #882",
        ]))
        map_world_near_kelaso_village.add_locations(get_location_names_with_ids([
            "World Map Chest ID #979",
            "World Map Chest ID #980",
            "World Map Chest ID #981",
        ]))
        map_world_gul_highlands.add_locations(get_location_names_with_ids([
            "World Map Chest ID #870",
            "World Map Chest ID #871",
            "World Map Chest ID #872",
            "World Map Chest ID #873",
            "World Map Chest ID #874",
            "World Map Chest ID #875",
        ]))
        map_world_island_of_the_dead.add_locations(get_location_names_with_ids([
            "World Map Chest ID #869",
        ]))
        map_world_near_slender_rock.add_locations(get_location_names_with_ids([
            "World Map Chest ID #919",
        ]))
        map_world_eastern_jibral_plains.add_locations(get_location_names_with_ids([
            "World Map Chest ID #887",
            "World Map Chest ID #888",
            "World Map Chest ID #890",
        ]))
        map_world_giant_snow_fields.add_locations(get_location_names_with_ids([
            "World Map Chest ID #945",
            "World Map Chest ID #946",
            "World Map Chest ID #947",
            "World Map Chest ID #948",
            "World Map Chest ID #949",
            "World Map Chest ID #950",
            "World Map Chest ID #951",
            "World Map Chest ID #952",
        ]))
        map_world_jibral_highlands.add_locations(get_location_names_with_ids([
            "World Map Chest ID #898",
            "World Map Chest ID #899",
            "World Map Chest ID #900",
            "World Map Chest ID #901",
            "World Map Chest ID #902",
        ]))
        map_world_eastern_lot_wilderness.add_locations(get_location_names_with_ids([
            "World Map Chest ID #853",
            "World Map Chest ID #854",
            "World Map Chest ID #855",
            "World Map Chest ID #856",
        ]))
        map_world_southwestern_deserted_island.add_locations(get_location_names_with_ids([
            "World Map Chest ID #975",
        ]))
        map_world_western_deserted_island.add_locations(get_location_names_with_ids([
            "World Map Chest ID #977",
            "World Map Chest ID #978",
        ]))
        map_world_canyon_east.add_locations(get_location_names_with_ids([
            "World Map Chest ID #906",
            "World Map Chest ID #907",
            "World Map Chest ID #908",
            "World Map Chest ID #909",
            "World Map Chest ID #910",
            "World Map Chest ID #911",
            "World Map Chest ID #912",
            "World Map Chest ID #913",
        ]))
        map_world_southern_lal_mountains.add_locations(get_location_names_with_ids([
            "World Map Chest ID #961",
            "World Map Chest ID #962",
            "World Map Chest ID #963",
            "World Map Chest ID #964",
        ]))
        map_world_exile_forest_north.add_locations(get_location_names_with_ids([
            "World Map Chest ID #893",
            "World Map Chest ID #894",
        ]))
        map_world_noluta_village_west.add_locations(get_location_names_with_ids([
            "World Map Chest ID #953",
            "World Map Chest ID #954",
            "World Map Chest ID #955",
            "World Map Chest ID #956",
            "World Map Chest ID #957",
        ]))
        map_world_pachess_plateau.add_locations(get_location_names_with_ids([
            "World Map Chest ID #914",
            "World Map Chest ID #917",
            "World Map Chest ID #918",
        ]))
        map_world_southern_deserted_island.add_locations(get_location_names_with_ids([
            "World Map Chest ID #976",
        ]))
        map_world_western_lot_wilderness.add_locations(get_location_names_with_ids([
            "World Map Chest ID #857",
            "World Map Chest ID #858",
            "World Map Chest ID #859",
            "World Map Chest ID #860",
            "World Map Chest ID #861",
            "World Map Chest ID #862",
        ]))
        map_world_near_jibral_castle.add_locations(get_location_names_with_ids([
            "World Map Chest ID #889",
        ]))
        map_world_lal_highlands.add_locations(get_location_names_with_ids([
            "World Map Chest ID #960",
        ]))
        map_world_canyon_west.add_locations(get_location_names_with_ids([
            "World Map Chest ID #920",
            "World Map Chest ID #942",
            "World Map Chest ID #943",
        ]))
        map_world_near_pachess_town.add_locations(get_location_names_with_ids([
            "World Map Chest ID #915",
            "World Map Chest ID #916",
        ]))
        map_world_wetlands.add_locations(get_location_names_with_ids([
            "World Map Chest ID #864",
            "World Map Chest ID #865",
            "World Map Chest ID #866",
            "World Map Chest ID #867",
            "World Map Chest ID #868",
        ]))
        map_world_great_desert.add_locations(get_location_names_with_ids([
            "World Map Chest ID #965",
            "World Map Chest ID #966",
            "World Map Chest ID #967",
            "World Map Chest ID #968",
            "World Map Chest ID #969",
            "World Map Chest ID #970",
            "World Map Chest ID #971",
            "World Map Chest ID #972",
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
        class_sword_master = world.get_region("Class Sword Master")
        class_black_magic = world.get_region("Class Black Magic")
        class_monk = world.get_region("Class Monk")
        class_generalist = world.get_region("Class Generalist")
        class_guardian = world.get_region("Class Guardian")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_white_magic = world.get_region("Class White Magic")
        class_assassin = world.get_region("Class Assassin")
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
        class_black_magic = world.get_region("Class Black Magic")
        class_monk = world.get_region("Class Monk")
        class_generalist = world.get_region("Class Generalist")
        class_guardian = world.get_region("Class Guardian")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_white_magic = world.get_region("Class White Magic")
        class_assassin = world.get_region("Class Assassin")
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
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")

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
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")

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