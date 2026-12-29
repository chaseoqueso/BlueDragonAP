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

REGION_ABBREVIATIONS : dict[str,str] = {
    "map_accessory_shop" : "Accessory Shop",
    "map_alumaru_village" : "Alumaru Village",
    "map_ancient_factory" : "Ancient Factory",
    "map_ancient_hospital_ruins_1f" : "Ancient Hospital Ruins - 1F",
    "map_ancient_hospital_ruins_2f" : "Ancient Hospital Ruins - 2F",
    "map_ancient_hospital_ruins_3f" : "Ancient Hospital Ruins - 3F",
    "map_ancient_hospital_ruins_entrance" : "Ancient Hospital Ruins - Entrance",
    "map_ancient_hospital_ruins_hall" : "Ancient Hospital Ruins - Hall",
    "map_ancient_hospital_ruins_urn_room" : "Ancient Hospital Ruins - Urn Room",
    "map_ancient_prison_moat" : "Ancient Prison - Moat",
    "map_ancient_ruins_caverns" : "Ancient Ruins - Caverns",
    "map_ancient_ruins_forest" : "Ancient Ruins - Forest",
    "map_aurora_ruins" : "Aurora Ruins",
    "map_baroy_town" : "Baroy Town",
    "map_baroy_town_gate_room" : "Baroy Town - Gate Room",
    "map_baroy_town_temple" : "Baroy Town - Temple",
    "map_baroy_town_temple_basement" : "Baroy Town - Temple Basement",
    "map_big_familys_house" : "Big Family's House",
    "map_blademasters_waiting_quarters" : "Blademasters' Waiting Quarters",
    "map_bodyguards_office" : "Bodyguard's Office",
    "map_cafe_jibral" : "Cafe Jibral",
    "map_castle_cube" : "Castle Cube",
    "class_assassin" : "Class Assassin",
    "class_assassin_jiro" : "Class Assassin - Jiro",
    "class_assassin_kluke" : "Class Assassin - Kluke",
    "class_assassin_marumaro" : "Class Assassin - Marumaro",
    "class_assassin_shu" : "Class Assassin - Shu",
    "class_assassin_zola" : "Class Assassin - Zola",
    "class_barrier_magic" : "Class Barrier Magic",
    "class_barrier_magic_jiro" : "Class Barrier Magic - Jiro",
    "class_barrier_magic_kluke" : "Class Barrier Magic - Kluke",
    "class_barrier_magic_marumaro" : "Class Barrier Magic - Marumaro",
    "class_barrier_magic_shu" : "Class Barrier Magic - Shu",
    "class_barrier_magic_zola" : "Class Barrier Magic - Zola",
    "class_black_magic" : "Class Black Magic",
    "class_black_magic_jiro" : "Class Black Magic - Jiro",
    "class_black_magic_kluke" : "Class Black Magic - Kluke",
    "class_black_magic_marumaro" : "Class Black Magic - Marumaro",
    "class_black_magic_shu" : "Class Black Magic - Shu",
    "class_black_magic_zola" : "Class Black Magic - Zola",
    "class_generalist" : "Class Generalist",
    "class_generalist_jiro" : "Class Generalist - Jiro",
    "class_generalist_kluke" : "Class Generalist - Kluke",
    "class_generalist_marumaro" : "Class Generalist - Marumaro",
    "class_generalist_shu" : "Class Generalist - Shu",
    "class_generalist_zola" : "Class Generalist - Zola",
    "class_guardian" : "Class Guardian",
    "class_guardian_jiro" : "Class Guardian - Jiro",
    "class_guardian_kluke" : "Class Guardian - Kluke",
    "class_guardian_marumaro" : "Class Guardian - Marumaro",
    "class_guardian_shu" : "Class Guardian - Shu",
    "class_guardian_zola" : "Class Guardian - Zola",
    "class_monk" : "Class Monk",
    "class_monk_jiro" : "Class Monk - Jiro",
    "class_monk_kluke" : "Class Monk - Kluke",
    "class_monk_marumaro" : "Class Monk - Marumaro",
    "class_monk_shu" : "Class Monk - Shu",
    "class_monk_zola" : "Class Monk - Zola",
    "class_support_magic" : "Class Support Magic",
    "class_support_magic_jiro" : "Class Support Magic - Jiro",
    "class_support_magic_kluke" : "Class Support Magic - Kluke",
    "class_support_magic_marumaro" : "Class Support Magic - Marumaro",
    "class_support_magic_shu" : "Class Support Magic - Shu",
    "class_support_magic_zola" : "Class Support Magic - Zola",
    "class_sword_master" : "Class Sword Master",
    "class_sword_master_jiro" : "Class Sword Master - Jiro",
    "class_sword_master_kluke" : "Class Sword Master - Kluke",
    "class_sword_master_marumaro" : "Class Sword Master - Marumaro",
    "class_sword_master_shu" : "Class Sword Master - Shu",
    "class_sword_master_zola" : "Class Sword Master - Zola",
    "class_white_magic" : "Class White Magic",
    "class_white_magic_jiro" : "Class White Magic - Jiro",
    "class_white_magic_kluke" : "Class White Magic - Kluke",
    "class_white_magic_marumaro" : "Class White Magic - Marumaro",
    "class_white_magic_shu" : "Class White Magic - Shu",
    "class_white_magic_zola" : "Class White Magic - Zola",
    "map_control_room" : "Control Room",
    "map_cube_worlds" : "Cube Worlds",
    "map_devour_forest" : "Devour Forest",
    "map_devour_village" : "Devour Village",
    "map_downloadable_content_map" : "Downloadable Content Map",
    "map_drill_machine" : "Drill Machine",
    "map_drill_machine_1f" : "Drill Machine - 1F",
    "map_drill_machine_2f" : "Drill Machine - 2F",
    "map_drill_machine_3f" : "Drill Machine - 3F",
    "map_drill_machine_cockpit" : "Drill Machine - Cockpit",
    "map_elders_house" : "Elder's House",
    "map_eternal_engine_lab" : "Eternal Engine Lab",
    "map_exile_forest" : "Exile Forest",
    "map_exile_forest_caverns" : "Exile Forest - Caverns",
    "map_farmers_house" : "Farmer's House",
    "map_feenus_house" : "Feenu's House",
    "map_flying_fortress" : "Flying Fortress",
    "map_flying_fortress_1f" : "Flying Fortress - 1F",
    "map_flying_fortress_2f" : "Flying Fortress - 2F",
    "map_flying_fortress_center_shaft" : "Flying Fortress - Center Shaft",
    "map_flying_fortress_deck" : "Flying Fortress - Deck",
    "map_flying_fortress_dock" : "Flying Fortress - Dock",
    "map_flying_fortress_engine_room_5" : "Flying Fortress - Engine Room 5",
    "map_flying_fortress_warp_device_hall" : "Flying Fortress - Warp Device Hall",
    "map_forest_of_the_dead" : "Forest of the Dead",
    "map_frados_house" : "Frado's House",
    "map_fushiras_workshop" : "Fushira's Workshop",
    "map_general_store" : "General Store",
    "map_general_store_1f" : "General Store - 1F",
    "map_general_store_2f" : "General Store - 2F",
    "map_giant_snow_fields" : "Giant Snow Fields",
    "map_glass_spires" : "Glass Spires",
    "map_guest_quarters" : "Guest Quarters",
    "map_gul_mountains" : "Gul Mountains",
    "map_head_doctors_room" : "Head Doctor's Room",
    "map_house_near_temple" : "House Near Temple",
    "map_house_by_general_store" : "House by General Store",
    "map_house_by_the_fountain" : "House by the Fountain",
    "map_inn" : "Inn",
    "map_inn_1f" : "Inn - 1F",
    "map_inn_2f" : "Inn - 2F",
    "map_item_merchants_tent" : "Item Merchant's Tent",
    "map_item_shop" : "Item Shop",
    "map_item_and_accessory_shop" : "Item and Accessory Shop",
    "map_jeelalas_manor" : "Jeelala's Manor",
    "map_jibral_castle_1f_great_hall" : "Jibral Castle - 1F Great Hall",
    "map_jibral_castle_2f_hallway" : "Jibral Castle - 2F Hallway",
    "map_jibral_castle_3f_hallway" : "Jibral Castle - 3F Hallway",
    "map_jibral_castle_basement_hallway" : "Jibral Castle - Basement Hallway",
    "map_jibral_castle_inner_courtyard" : "Jibral Castle - Inner Courtyard ",
    "map_jibral_castle_rooftop" : "Jibral Castle - Rooftop",
    "map_jibral_castle_throne_room" : "Jibral Castle - Throne Room",
    "map_jibral_castle_town" : "Jibral Castle Town",
    "map_jibral_castle_town_bell_tower" : "Jibral Castle Town - Bell Tower",
    "map_jibral_castle_town_castle_gate" : "Jibral Castle Town - Castle Gate",
    "map_jiros_family_tent" : "Jiro's Family Tent",
    "map_jiros_house_1f" : "Jiro's House - 1F",
    "map_jiros_house_2f" : "Jiro's House - 2F",
    "map_kelaso_lodge" : "Kelaso Lodge",
    "map_kelaso_village" : "Kelaso Village",
    "map_kelaso_village_underground" : "Kelaso Village - Underground",
    "map_kings_quarters" : "King's Quarters",
    "map_kitchen" : "Kitchen",
    "map_klukes_house_1f" : "Kluke's House - 1F",
    "map_klukes_house_2f" : "Kluke's House - 2F",
    "map_lago_village" : "Lago Village",
    "map_large_familys_house" : "Large Family's House",
    "map_laser_field" : "Laser Field",
    "map_lasercontrol_facility" : "Laser-Control Facility",
    "map_lot_wilderness_east" : "Lot Wilderness - East",
    "map_lot_wilderness_west" : "Lot Wilderness - West",
    "map_lounge" : "Lounge",
    "map_maintenance_room" : "Maintenance Room",
    "map_marumaros_house_1f" : "Marumaro's House - 1F",
    "map_marumaros_house_basement" : "Marumaro's House - Basement",
    "map_mecha_base_1f" : "Mecha Base - 1F",
    "map_mecha_base_2f" : "Mecha Base - 2F",
    "map_mecha_base_3f" : "Mecha Base - 3F",
    "map_mecha_base_4f" : "Mecha Base - 4F",
    "map_mecha_base_top_floor" : "Mecha Base - Top Floor",
    "map_mecha_robo_cube" : "Mecha Robo Cube",
    "map_mechat_crash_site" : "Mechat Crash Site",
    "map_mechat_dock" : "Mechat Dock",
    "map_mechat_lab" : "Mechat Lab",
    "map_minister_of_states_hall" : "Minister of State's Hall",
    "map_mountain_cube" : "Mountain Cube",
    "map_mr_bederays_house" : "Mr. Bederay's House",
    "map_mural_town" : "Mural Town",
    "map_mural_valley_east" : "Mural Valley - East",
    "map_mural_valley_west" : "Mural Valley - West",
    "map_nenes_fortress_1f_hallway" : "Nene's Fortress - 1F Hallway",
    "map_nenes_fortress_1f_sand_chamber" : "Nene's Fortress - 1F Sand Chamber",
    "map_nenes_fortress_2f_hallway" : "Nene's Fortress - 2F Hallway",
    "map_nenes_fortress_2f_storm_chamber" : "Nene's Fortress - 2F Storm Chamber",
    "map_nenes_fortress_3f_hallway" : "Nene's Fortress - 3F Hallway",
    "map_nenes_fortress_3f_moon_chamber" : "Nene's Fortress - 3F Moon Chamber",
    "map_nenes_fortress_4f_hallway" : "Nene's Fortress - 4F Hallway",
    "map_nenes_fortress_4f_machine_chamber" : "Nene's Fortress - 4F Machine Chamber",
    "map_nenes_fortress_5f_hallway" : "Nene's Fortress - 5F Hallway",
    "map_nenes_fortress_5f_servant_chamber" : "Nene's Fortress - 5F Servant Chamber",
    "map_nenes_fortress_pit" : "Nene's Fortress - Pit",
    "map_nenes_fortress_top_floor" : "Nene's Fortress - Top Floor",
    "map_noluta_village" : "Noluta Village",
    "map_old_ladys_house_1f" : "Old Lady's House - 1F",
    "map_old_ladys_house_2f" : "Old Lady's House - 2F",
    "map_old_mans_house" : "Old Man's House",
    "map_pachess_town" : "Pachess Town",
    "map_pachess_town_underground" : "Pachess Town - Underground",
    "map_pacifists_house" : "Pacifist's House ",
    "map_plantlovers_house_1f" : "Plant-Lover's House - 1F",
    "map_plantlovers_house_basement" : "Plant-Lover's House - Basement",
    "map_primitive_cube" : "Primitive Cube",
    "map_primitive_cube_cauldron_chamber" : "Primitive Cube - Cauldron Chamber",
    "map_primitive_cube_controller_chamber" : "Primitive Cube - Controller Chamber",
    "map_primitive_cube_depths" : "Primitive Cube - Depths",
    "map_primitive_cube_level_1" : "Primitive Cube - Level 1",
    "map_primitive_cube_level_2" : "Primitive Cube - Level 2",
    "map_primitive_cube_sanctuary_chamber" : "Primitive Cube - Sanctuary Chamber",
    "map_private_house" : "Private House",
    "map_private_house_village_outskirts" : "Private House - Village Outskirts",
    "map_rare_accessory_shop" : "Rare Accessory Shop",
    "map_rebuilding_garage" : "Rebuilding Garage",
    "map_road_to_jibral" : "Road to Jibral",
    "map_scholars_house" : "Scholar's House",
    "map_sea_cube_deepest_area" : "Sea Cube - Deepest Area",
    "map_sea_cube_hall" : "Sea Cube - Hall",
    "map_sea_cube_level_1" : "Sea Cube - Level 1",
    "map_sea_cube_level_2" : "Sea Cube - Level 2",
    "map_sea_cube_level_3" : "Sea Cube - Level 3",
    "map_senior_ministers_hall" : "Senior Minister's Hall",
    "map_shady_room" : "Shady Room",
    "map_sheep_tribe_camp_forest" : "Sheep Tribe Camp - Forest",
    "map_sheep_tribe_camp_lal_mountains" : "Sheep Tribe Camp - Lal Mountains",
    "map_sheep_tribe_camp_wilderness" : "Sheep Tribe Camp - Wilderness",
    "map_shop" : "Shop",
    "map_shus_house" : "Shu's House",
    "map_small_house" : "Small House",
    "map_soldiers_waiting_quarters" : "Soldiers' Waiting Quarters",
    "map_spell_shop" : "Spell Shop",
    "map_spell_and_accessory_shop" : "Spell and Accessory Shop",
    "map_surasuras_friends_house" : "Sura-Sura's Friend's House",
    "map_talta_village" : "Talta Village",
    "map_talta_village_camp" : "Talta Village Camp",
    "map_tent" : "Tent",
    "map_town_hall" : "Town Hall",
    "map_treasure_storehouse" : "Treasure Storehouse",
    "map_treasure_storehouse_1b" : "Treasure Storehouse - 1B",
    "map_treasure_storehouse_2b" : "Treasure Storehouse - 2B",
    "map_underground_river" : "Underground River",
    "map_undersea_caverns" : "Undersea Caverns",
    "map_upper_mecha_base_1f" : "Upper Mecha Base - 1F",
    "map_upper_mecha_base_2f" : "Upper Mecha Base - 2F",
    "map_upper_mecha_base_3f" : "Upper Mecha Base - 3F",
    "map_upper_mecha_base_4f" : "Upper Mecha Base - 4F",
    "map_upper_mecha_base_top_floor" : "Upper Mecha Base - Top Floor",
    "map_vase_workshop" : "Vase Workshop",
    "map_village_chiefs_house_1f" : "Village Chief's House - 1F",
    "map_village_chiefs_house_basement" : "Village Chief's House - Basement",
    "map_village_cube" : "Village Cube",
    "map_waiting_room_1f" : "Waiting Room - 1F",
    "map_waiting_room_2f" : "Waiting Room - 2F",
    "warps" : "Warp Points",
    "map_wire_highlands" : "Wire Highlands",
    "map_world_canyon_east" : "World - Canyon - East",
    "map_world_canyon_west" : "World - Canyon - West",
    "map_world_cliff_road" : "World - Cliff Road",
    "map_world_coastal_road" : "World - Coastal Road",
    "map_world_devour_forest" : "World - Devour Forest",
    "map_world_eastern_deserted_island" : "World - Eastern Deserted Island",
    "map_world_eastern_jibral_plains" : "World - Eastern Jibral Plains",
    "map_world_eastern_lot_wilderness" : "World - Eastern Lot Wilderness ",
    "map_world_exile_forest" : "World - Exile Forest",
    "map_world_exile_forest_north" : "World - Exile Forest - North",
    "map_world_giant_ice_mountains" : "World - Giant Ice Mountains",
    "map_world_giant_snow_fields" : "World - Giant Snow Fields",
    "map_world_great_desert" : "World - Great Desert",
    "map_world_gul_highlands" : "World - Gul Highlands",
    "map_world_gul_mountains" : "World - Gul Mountains",
    "map_world_heavy_snow_mountains" : "World - Heavy Snow Mountains",
    "map_world_island_of_the_dead" : "World - Island of the Dead",
    "map_world_jibral_highlands" : "World - Jibral Highlands",
    "map_world_jibral_mountains" : "World - Jibral Mountains",
    "map_world_lago_village_south" : "World - Lago Village - South",
    "map_world_lal_highlands" : "World - Lal Highlands",
    "map_world_laser_field" : "World - Laser Field",
    "map_world_mechat_dock" : "World - Mechat Dock",
    "map_world_mural_valley" : "World - Mural Valley",
    "map_world_near_alumaru_village" : "World - Near Alumaru Village",
    "map_world_near_ancient_prison" : "World - Near Ancient Prison",
    "map_world_near_ancient_ruins_forest" : "World - Near Ancient Ruins - Forest",
    "map_world_near_aurora_ruins" : "World - Near Aurora Ruins",
    "map_world_near_devour_village" : "World - Near Devour Village",
    "map_world_near_exile_forest" : "World - Near Exile Forest",
    "map_world_near_jibral_castle" : "World - Near Jibral Castle",
    "map_world_near_kelaso_village" : "World - Near Kelaso Village",
    "map_world_near_lago_village" : "World - Near Lago Village",
    "map_world_near_mechat_crash_site" : "World - Near Mechat Crash Site",
    "map_world_near_noluta_village" : "World - Near Noluta Village",
    "map_world_near_pachess_town" : "World - Near Pachess Town",
    "map_world_near_slender_rock" : "World - Near Slender Rock",
    "map_world_near_talta_village" : "World - Near Talta Village",
    "map_world_noluta_village_west" : "World - Noluta Village - West",
    "map_world_northern_giant_ice_fields" : "World - Northern Giant Ice Fields",
    "map_world_northern_jibral_plains" : "World - Northern Jibral Plains",
    "map_world_northern_lal_mountains" : "World - Northern Lal Mountains",
    "map_world_pachess_plateau" : "World - Pachess Plateau ",
    "map_world_road_to_jibral" : "World - Road to Jibral",
    "map_world_sea" : "World - Sea",
    "map_world_southern_deserted_island" : "World - Southern Deserted Island",
    "map_world_southern_giant_ice_fields" : "World - Southern Giant Ice Fields",
    "map_world_southern_jibral_plains" : "World - Southern Jibral Plains",
    "map_world_southern_lal_mountains" : "World - Southern Lal Mountains",
    "map_world_southwestern_deserted_island" : "World - Southwestern Deserted Island",
    "map_world_talta_mountains" : "World - Talta Mountains",
    "map_world_western_deserted_island" : "World - Western Deserted Island",
    "map_world_western_jibral_plains" : "World - Western Jibral Plains",
    "map_world_western_lot_wilderness" : "World - Western Lot Wilderness ",
    "map_world_wetlands" : "World - Wetlands",
    "map_world_wire_highlands" : "World - Wire Highlands",
    "map_young_couples_house" : "Young Couple's House",
    "map_zolas_quarters" : "Zola's Quarters",
}

def create_and_connect_regions(world: BlueDragonWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: BlueDragonWorld) -> None:
    regions: set[Region] = set()

    # Generated Regions
    if world.options.chestsanity == "true":
        regions.add(Region("General Store - 1F", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - 1F", world.player, world.multiworld))
        regions.add(Region("Elder's House", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - 2F", world.player, world.multiworld))
        regions.add(Region("Sheep Tribe Camp - Lal Mountains", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 5F Hallway", world.player, world.multiworld))
        regions.add(Region("World - Southern Jibral Plains", world.player, world.multiworld))
        regions.add(Region("Sheep Tribe Camp - Forest", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - 3F", world.player, world.multiworld))
        regions.add(Region("World - Mural Valley", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - Top Floor", world.player, world.multiworld))
        regions.add(Region("World - Eastern Jibral Plains", world.player, world.multiworld))
        regions.add(Region("World - Noluta Village - West", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Level 3", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 4F Machine Chamber", world.player, world.multiworld))
        regions.add(Region("Rare Accessory Shop", world.player, world.multiworld))
        regions.add(Region("Kelaso Village", world.player, world.multiworld))
        regions.add(Region("Inn - 2F", world.player, world.multiworld))
        regions.add(Region("Lago Village", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Temple", world.player, world.multiworld))
        regions.add(Region("World - Near Jibral Castle", world.player, world.multiworld))
        regions.add(Region("Cube Worlds", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Controller Chamber", world.player, world.multiworld))
        regions.add(Region("World - Near Lago Village", world.player, world.multiworld))
        regions.add(Region("Forest of the Dead", world.player, world.multiworld))
        regions.add(Region("World - Pachess Plateau ", world.player, world.multiworld))
        regions.add(Region("World - Lal Highlands", world.player, world.multiworld))
        regions.add(Region("World - Gul Highlands", world.player, world.multiworld))
        regions.add(Region("Waiting Room - 1F", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Depths", world.player, world.multiworld))
        regions.add(Region("Guest Quarters", world.player, world.multiworld))
        regions.add(Region("Young Couple's House", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - Engine Room 5", world.player, world.multiworld))
        regions.add(Region("Mountain Cube", world.player, world.multiworld))
        regions.add(Region("Drill Machine - 3F", world.player, world.multiworld))
        regions.add(Region("Flying Fortress", world.player, world.multiworld))
        regions.add(Region("Item Shop", world.player, world.multiworld))
        regions.add(Region("Scholar's House", world.player, world.multiworld))
        regions.add(Region("World - Giant Ice Mountains", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower", world.player, world.multiworld))
        regions.add(Region("World - Western Deserted Island", world.player, world.multiworld))
        regions.add(Region("World - Southern Deserted Island", world.player, world.multiworld))
        regions.add(Region("Spell Shop", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Cauldron Chamber", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - Top Floor", world.player, world.multiworld))
        regions.add(Region("Plant-Lover's House - Basement", world.player, world.multiworld))
        regions.add(Region("Devour Village", world.player, world.multiworld))
        regions.add(Region("World - Western Lot Wilderness ", world.player, world.multiworld))
        regions.add(Region("World - Southwestern Deserted Island", world.player, world.multiworld))
        regions.add(Region("World - Near Noluta Village", world.player, world.multiworld))
        regions.add(Region("Shu's House", world.player, world.multiworld))
        regions.add(Region("Kitchen", world.player, world.multiworld))
        regions.add(Region("Laser-Control Facility", world.player, world.multiworld))
        regions.add(Region("Wire Highlands", world.player, world.multiworld))
        regions.add(Region("World - Gul Mountains", world.player, world.multiworld))
        regions.add(Region("Jeelala's Manor", world.player, world.multiworld))
        regions.add(Region("Lot Wilderness - East", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 2F Hallway", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 2F", world.player, world.multiworld))
        regions.add(Region("Spell and Accessory Shop", world.player, world.multiworld))
        regions.add(Region("Blademasters' Waiting Quarters", world.player, world.multiworld))
        regions.add(Region("Talta Village Camp", world.player, world.multiworld))
        regions.add(Region("Kluke's House - 1F", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 2F Storm Chamber", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - Basement Hallway", world.player, world.multiworld))
        regions.add(Region("World - Jibral Mountains", world.player, world.multiworld))
        regions.add(Region("Drill Machine", world.player, world.multiworld))
        regions.add(Region("World - Canyon - West", world.player, world.multiworld))
        regions.add(Region("World - Near Pachess Town", world.player, world.multiworld))
        regions.add(Region("General Store", world.player, world.multiworld))
        regions.add(Region("Mechat Dock", world.player, world.multiworld))
        regions.add(Region("World - Near Slender Rock", world.player, world.multiworld))
        regions.add(Region("Alumaru Village", world.player, world.multiworld))
        regions.add(Region("Road to Jibral", world.player, world.multiworld))
        regions.add(Region("Mural Valley - West", world.player, world.multiworld))
        regions.add(Region("Cafe Jibral", world.player, world.multiworld))
        regions.add(Region("World - Western Jibral Plains", world.player, world.multiworld))
        regions.add(Region("Sheep Tribe Camp - Wilderness", world.player, world.multiworld))
        regions.add(Region("Feenu's House", world.player, world.multiworld))
        regions.add(Region("World - Northern Lal Mountains", world.player, world.multiworld))
        regions.add(Region("Drill Machine - Cockpit", world.player, world.multiworld))
        regions.add(Region("Exile Forest - Caverns", world.player, world.multiworld))
        regions.add(Region("World - Near Ancient Ruins - Forest", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 3F Hallway", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - Throne Room", world.player, world.multiworld))
        regions.add(Region("Soldiers' Waiting Quarters", world.player, world.multiworld))
        regions.add(Region("Village Chief's House - 1F", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 3F Hallway", world.player, world.multiworld))
        regions.add(Region("World - Cliff Road", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - Deck", world.player, world.multiworld))
        regions.add(Region("Eternal Engine Lab", world.player, world.multiworld))
        regions.add(Region("Lot Wilderness - West", world.player, world.multiworld))
        regions.add(Region("World - Near Ancient Prison", world.player, world.multiworld))
        regions.add(Region("Village Chief's House - Basement", world.player, world.multiworld))
        regions.add(Region("World - Road to Jibral", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 2F Hallway", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - Warp Device Hall", world.player, world.multiworld))
        regions.add(Region("Zola's Quarters", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Temple Basement", world.player, world.multiworld))
        regions.add(Region("World - Near Exile Forest", world.player, world.multiworld))
        regions.add(Region("Treasure Storehouse", world.player, world.multiworld))
        regions.add(Region("Shady Room", world.player, world.multiworld))
        regions.add(Region("Drill Machine - 1F", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Hall", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Deepest Area", world.player, world.multiworld))
        regions.add(Region("Mural Town", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Level 2", world.player, world.multiworld))
        regions.add(Region("Marumaro's House - 1F", world.player, world.multiworld))
        regions.add(Region("Mr. Bederay's House", world.player, world.multiworld))
        regions.add(Region("World - Island of the Dead", world.player, world.multiworld))
        regions.add(Region("Old Lady's House - 1F", world.player, world.multiworld))
        regions.add(Region("Glass Spires", world.player, world.multiworld))
        regions.add(Region("Town Hall", world.player, world.multiworld))
        regions.add(Region("Ancient Factory", world.player, world.multiworld))
        regions.add(Region("World - Northern Giant Ice Fields", world.player, world.multiworld))
        regions.add(Region("Fushira's Workshop", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - Rooftop", world.player, world.multiworld))
        regions.add(Region("Bodyguard's Office", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - Dock", world.player, world.multiworld))
        regions.add(Region("Underground River", world.player, world.multiworld))
        regions.add(Region("Tent", world.player, world.multiworld))
        regions.add(Region("Pacifist's House ", world.player, world.multiworld))
        regions.add(Region("Ancient Ruins - Forest", world.player, world.multiworld))
        regions.add(Region("Lounge", world.player, world.multiworld))
        regions.add(Region("Kelaso Lodge", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Gate Room", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 3F", world.player, world.multiworld))
        regions.add(Region("World - Northern Jibral Plains", world.player, world.multiworld))
        regions.add(Region("World - Exile Forest", world.player, world.multiworld))
        regions.add(Region("World - Exile Forest - North", world.player, world.multiworld))
        regions.add(Region("Undersea Caverns", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 3F Moon Chamber", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 5F Servant Chamber", world.player, world.multiworld))
        regions.add(Region("Jiro's House - 1F", world.player, world.multiworld))
        regions.add(Region("Downloadable Content Map", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - 2F", world.player, world.multiworld))
        regions.add(Region("Jiro's House - 2F", world.player, world.multiworld))
        regions.add(Region("Control Room", world.player, world.multiworld))
        regions.add(Region("Talta Village", world.player, world.multiworld))
        regions.add(Region("Item and Accessory Shop", world.player, world.multiworld))
        regions.add(Region("Drill Machine - 2F", world.player, world.multiworld))
        regions.add(Region("Big Family's House", world.player, world.multiworld))
        regions.add(Region("World - Devour Forest", world.player, world.multiworld))
        regions.add(Region("World - Southern Giant Ice Fields", world.player, world.multiworld))
        regions.add(Region("Small House", world.player, world.multiworld))
        regions.add(Region("World - Great Desert", world.player, world.multiworld))
        regions.add(Region("World - Sea", world.player, world.multiworld))
        regions.add(Region("Noluta Village", world.player, world.multiworld))
        regions.add(Region("World - Eastern Lot Wilderness ", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Underground", world.player, world.multiworld))
        regions.add(Region("Kelaso Village - Underground", world.player, world.multiworld))
        regions.add(Region("Old Lady's House - 2F", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 1F Hallway", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Level 2", world.player, world.multiworld))
        regions.add(Region("Primitive Cube", world.player, world.multiworld))
        regions.add(Region("Treasure Storehouse - 1B", world.player, world.multiworld))
        regions.add(Region("Village Cube", world.player, world.multiworld))
        regions.add(Region("World - Southern Lal Mountains", world.player, world.multiworld))
        regions.add(Region("World - Near Alumaru Village", world.player, world.multiworld))
        regions.add(Region("World - Giant Snow Fields", world.player, world.multiworld))
        regions.add(Region("Devour Forest", world.player, world.multiworld))
        regions.add(Region("Inn", world.player, world.multiworld))
        regions.add(Region("World - Near Kelaso Village", world.player, world.multiworld))
        regions.add(Region("Maintenance Room", world.player, world.multiworld))
        regions.add(Region("World - Wire Highlands", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 2F", world.player, world.multiworld))
        regions.add(Region("World - Heavy Snow Mountains", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - Entrance", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - Center Shaft", world.player, world.multiworld))
        regions.add(Region("Exile Forest", world.player, world.multiworld))
        regions.add(Region("Frado's House", world.player, world.multiworld))
        regions.add(Region("Accessory Shop", world.player, world.multiworld))
        regions.add(Region("World - Wetlands", world.player, world.multiworld))
        regions.add(Region("Private House - Village Outskirts", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 1F", world.player, world.multiworld))
        regions.add(Region("World - Near Devour Village", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 4F Hallway", world.player, world.multiworld))
        regions.add(Region("House by General Store", world.player, world.multiworld))
        regions.add(Region("Inn - 1F", world.player, world.multiworld))
        regions.add(Region("Marumaro's House - Basement", world.player, world.multiworld))
        regions.add(Region("Private House", world.player, world.multiworld))
        regions.add(Region("World - Coastal Road", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - Inner Courtyard ", world.player, world.multiworld))
        regions.add(Region("Mecha Robo Cube", world.player, world.multiworld))
        regions.add(Region("Gul Mountains", world.player, world.multiworld))
        regions.add(Region("Mural Valley - East", world.player, world.multiworld))
        regions.add(Region("World - Lago Village - South", world.player, world.multiworld))
        regions.add(Region("Treasure Storehouse - 2B", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Level 1", world.player, world.multiworld))
        regions.add(Region("World - Eastern Deserted Island", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - Hall", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 1F", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 4F", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 1F Sand Chamber", world.player, world.multiworld))
        regions.add(Region("World - Jibral Highlands", world.player, world.multiworld))
        regions.add(Region("Head Doctor's Room", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 4F", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Sanctuary Chamber", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - Urn Room", world.player, world.multiworld))
        regions.add(Region("Kluke's House - 2F", world.player, world.multiworld))
        regions.add(Region("World - Near Talta Village", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - Pit", world.player, world.multiworld))
        regions.add(Region("House Near Temple", world.player, world.multiworld))
        regions.add(Region("Large Family's House", world.player, world.multiworld))
        regions.add(Region("Mechat Crash Site", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 3F", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Level 1", world.player, world.multiworld))
        regions.add(Region("King's Quarters", world.player, world.multiworld))
        regions.add(Region("World - Laser Field", world.player, world.multiworld))
        regions.add(Region("Mechat Lab", world.player, world.multiworld))
        regions.add(Region("Laser Field", world.player, world.multiworld))
        regions.add(Region("Ancient Prison - Moat", world.player, world.multiworld))
        regions.add(Region("Aurora Ruins", world.player, world.multiworld))
        regions.add(Region("Shop", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - 1F", world.player, world.multiworld))
        regions.add(Region("Castle Cube", world.player, world.multiworld))
        regions.add(Region("World - Canyon - East", world.player, world.multiworld))
        regions.add(Region("Mecha Base - Top Floor", world.player, world.multiworld))
        regions.add(Region("Giant Snow Fields", world.player, world.multiworld))
        regions.add(Region("Ancient Ruins - Caverns", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Castle Gate", world.player, world.multiworld))
        regions.add(Region("Senior Minister's Hall", world.player, world.multiworld))
        regions.add(Region("General Store - 2F", world.player, world.multiworld))
        regions.add(Region("Farmer's House", world.player, world.multiworld))
        regions.add(Region("Item Merchant's Tent", world.player, world.multiworld))
        regions.add(Region("Pachess Town", world.player, world.multiworld))
        regions.add(Region("Vase Workshop", world.player, world.multiworld))
        regions.add(Region("World - Near Aurora Ruins", world.player, world.multiworld))
        regions.add(Region("Jiro's Family Tent", world.player, world.multiworld))
        regions.add(Region("Rebuilding Garage", world.player, world.multiworld))
        regions.add(Region("Baroy Town", world.player, world.multiworld))
        regions.add(Region("World - Mechat Dock", world.player, world.multiworld))
        regions.add(Region("World - Near Mechat Crash Site", world.player, world.multiworld))
        regions.add(Region("Waiting Room - 2F", world.player, world.multiworld))
        regions.add(Region("Minister of State's Hall", world.player, world.multiworld))
        regions.add(Region("House by the Fountain", world.player, world.multiworld))
        regions.add(Region("Old Man's House", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town", world.player, world.multiworld))
        regions.add(Region("Plant-Lover's House - 1F", world.player, world.multiworld))
        regions.add(Region("World - Talta Mountains", world.player, world.multiworld))
        regions.add(Region("Sura-Sura's Friend's House", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall", world.player, world.multiworld))
    if world.options.warpsanity == "warp_points":
        regions.add(Region("Warp Points", world.player, world.multiworld))
    if world.options.warpsanity == "warp_keys":
        regions.add(Region("Warp Points", world.player, world.multiworld))
    if world.options.warpsanity == "warp_points_and_keys":
        regions.add(Region("Warp Points", world.player, world.multiworld))
    if world.options.skillsanity == "no_requirements_global":
        regions.add(Region("Class Sword Master", world.player, world.multiworld))
        regions.add(Region("Class Black Magic", world.player, world.multiworld))
        regions.add(Region("Class Monk", world.player, world.multiworld))
        regions.add(Region("Class Generalist", world.player, world.multiworld))
        regions.add(Region("Class Guardian", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic", world.player, world.multiworld))
        regions.add(Region("Class White Magic", world.player, world.multiworld))
        regions.add(Region("Class Assassin", world.player, world.multiworld))
        regions.add(Region("Class Support Magic", world.player, world.multiworld))
    if world.options.skillsanity == "requires_rank_global":
        regions.add(Region("Class Sword Master", world.player, world.multiworld))
        regions.add(Region("Class Black Magic", world.player, world.multiworld))
        regions.add(Region("Class Monk", world.player, world.multiworld))
        regions.add(Region("Class Generalist", world.player, world.multiworld))
        regions.add(Region("Class Guardian", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic", world.player, world.multiworld))
        regions.add(Region("Class White Magic", world.player, world.multiworld))
        regions.add(Region("Class Assassin", world.player, world.multiworld))
        regions.add(Region("Class Support Magic", world.player, world.multiworld))
    if world.options.skillsanity == "no_requirements_per_character":
        regions.add(Region("Class Support Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Shu", world.player, world.multiworld))
        regions.add(Region("Class Monk - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Shu", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Shu", world.player, world.multiworld))
        regions.add(Region("Class Monk - Zola", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Zola", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Zola", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Zola", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Marumaro", world.player, world.multiworld))
    if world.options.skillsanity == "requires_rank_per_character":
        regions.add(Region("Class Support Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Shu", world.player, world.multiworld))
        regions.add(Region("Class Monk - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Shu", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Shu", world.player, world.multiworld))
        regions.add(Region("Class Monk - Zola", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Zola", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Zola", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Zola", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Marumaro", world.player, world.multiworld))

    world.multiworld.regions += regions


def connect_regions(world: BlueDragonWorld) -> None:
    if world.options.chestsanity == "true":
        map_accessory_shop = world.get_region("Accessory Shop")
        map_alumaru_village = world.get_region("Alumaru Village")
        map_ancient_factory = world.get_region("Ancient Factory")
        map_ancient_hospital_ruins_1f = world.get_region("Ancient Hospital Ruins - 1F")
        map_ancient_hospital_ruins_2f = world.get_region("Ancient Hospital Ruins - 2F")
        map_ancient_hospital_ruins_3f = world.get_region("Ancient Hospital Ruins - 3F")
        map_ancient_hospital_ruins_entrance = world.get_region("Ancient Hospital Ruins - Entrance")
        map_ancient_hospital_ruins_hall = world.get_region("Ancient Hospital Ruins - Hall")
        map_ancient_hospital_ruins_urn_room = world.get_region("Ancient Hospital Ruins - Urn Room")
        map_ancient_prison_moat = world.get_region("Ancient Prison - Moat")
        map_ancient_ruins_caverns = world.get_region("Ancient Ruins - Caverns")
        map_ancient_ruins_forest = world.get_region("Ancient Ruins - Forest")
        map_aurora_ruins = world.get_region("Aurora Ruins")
        map_baroy_town = world.get_region("Baroy Town")
        map_baroy_town_gate_room = world.get_region("Baroy Town - Gate Room")
        map_baroy_town_temple = world.get_region("Baroy Town - Temple")
        map_baroy_town_temple_basement = world.get_region("Baroy Town - Temple Basement")
        map_big_familys_house = world.get_region("Big Family's House")
        map_blademasters_waiting_quarters = world.get_region("Blademasters' Waiting Quarters")
        map_bodyguards_office = world.get_region("Bodyguard's Office")
        map_cafe_jibral = world.get_region("Cafe Jibral")
        map_castle_cube = world.get_region("Castle Cube")
        map_control_room = world.get_region("Control Room")
        map_cube_worlds = world.get_region("Cube Worlds")
        map_devour_forest = world.get_region("Devour Forest")
        map_devour_village = world.get_region("Devour Village")
        map_downloadable_content_map = world.get_region("Downloadable Content Map")
        map_drill_machine = world.get_region("Drill Machine")
        map_drill_machine_1f = world.get_region("Drill Machine - 1F")
        map_drill_machine_2f = world.get_region("Drill Machine - 2F")
        map_drill_machine_3f = world.get_region("Drill Machine - 3F")
        map_drill_machine_cockpit = world.get_region("Drill Machine - Cockpit")
        map_elders_house = world.get_region("Elder's House")
        map_eternal_engine_lab = world.get_region("Eternal Engine Lab")
        map_exile_forest = world.get_region("Exile Forest")
        map_exile_forest_caverns = world.get_region("Exile Forest - Caverns")
        map_farmers_house = world.get_region("Farmer's House")
        map_feenus_house = world.get_region("Feenu's House")
        map_flying_fortress = world.get_region("Flying Fortress")
        map_flying_fortress_1f = world.get_region("Flying Fortress - 1F")
        map_flying_fortress_2f = world.get_region("Flying Fortress - 2F")
        map_flying_fortress_center_shaft = world.get_region("Flying Fortress - Center Shaft")
        map_flying_fortress_deck = world.get_region("Flying Fortress - Deck")
        map_flying_fortress_dock = world.get_region("Flying Fortress - Dock")
        map_flying_fortress_engine_room_5 = world.get_region("Flying Fortress - Engine Room 5")
        map_flying_fortress_warp_device_hall = world.get_region("Flying Fortress - Warp Device Hall")
        map_forest_of_the_dead = world.get_region("Forest of the Dead")
        map_frados_house = world.get_region("Frado's House")
        map_fushiras_workshop = world.get_region("Fushira's Workshop")
        map_general_store = world.get_region("General Store")
        map_general_store_1f = world.get_region("General Store - 1F")
        map_general_store_2f = world.get_region("General Store - 2F")
        map_giant_snow_fields = world.get_region("Giant Snow Fields")
        map_glass_spires = world.get_region("Glass Spires")
        map_guest_quarters = world.get_region("Guest Quarters")
        map_gul_mountains = world.get_region("Gul Mountains")
        map_head_doctors_room = world.get_region("Head Doctor's Room")
        map_house_near_temple = world.get_region("House Near Temple")
        map_house_by_general_store = world.get_region("House by General Store")
        map_house_by_the_fountain = world.get_region("House by the Fountain")
        map_inn = world.get_region("Inn")
        map_inn_1f = world.get_region("Inn - 1F")
        map_inn_2f = world.get_region("Inn - 2F")
        map_item_merchants_tent = world.get_region("Item Merchant's Tent")
        map_item_shop = world.get_region("Item Shop")
        map_item_and_accessory_shop = world.get_region("Item and Accessory Shop")
        map_jeelalas_manor = world.get_region("Jeelala's Manor")
        map_jibral_castle_1f_great_hall = world.get_region("Jibral Castle - 1F Great Hall")
        map_jibral_castle_2f_hallway = world.get_region("Jibral Castle - 2F Hallway")
        map_jibral_castle_3f_hallway = world.get_region("Jibral Castle - 3F Hallway")
        map_jibral_castle_basement_hallway = world.get_region("Jibral Castle - Basement Hallway")
        map_jibral_castle_inner_courtyard = world.get_region("Jibral Castle - Inner Courtyard ")
        map_jibral_castle_rooftop = world.get_region("Jibral Castle - Rooftop")
        map_jibral_castle_throne_room = world.get_region("Jibral Castle - Throne Room")
        map_jibral_castle_town = world.get_region("Jibral Castle Town")
        map_jibral_castle_town_bell_tower = world.get_region("Jibral Castle Town - Bell Tower")
        map_jibral_castle_town_castle_gate = world.get_region("Jibral Castle Town - Castle Gate")
        map_jiros_family_tent = world.get_region("Jiro's Family Tent")
        map_jiros_house_1f = world.get_region("Jiro's House - 1F")
        map_jiros_house_2f = world.get_region("Jiro's House - 2F")
        map_kelaso_lodge = world.get_region("Kelaso Lodge")
        map_kelaso_village = world.get_region("Kelaso Village")
        map_kelaso_village_underground = world.get_region("Kelaso Village - Underground")
        map_kings_quarters = world.get_region("King's Quarters")
        map_kitchen = world.get_region("Kitchen")
        map_klukes_house_1f = world.get_region("Kluke's House - 1F")
        map_klukes_house_2f = world.get_region("Kluke's House - 2F")
        map_lago_village = world.get_region("Lago Village")
        map_large_familys_house = world.get_region("Large Family's House")
        map_laser_field = world.get_region("Laser Field")
        map_lasercontrol_facility = world.get_region("Laser-Control Facility")
        map_lot_wilderness_east = world.get_region("Lot Wilderness - East")
        map_lot_wilderness_west = world.get_region("Lot Wilderness - West")
        map_lounge = world.get_region("Lounge")
        map_maintenance_room = world.get_region("Maintenance Room")
        map_marumaros_house_1f = world.get_region("Marumaro's House - 1F")
        map_marumaros_house_basement = world.get_region("Marumaro's House - Basement")
        map_mecha_base_1f = world.get_region("Mecha Base - 1F")
        map_mecha_base_2f = world.get_region("Mecha Base - 2F")
        map_mecha_base_3f = world.get_region("Mecha Base - 3F")
        map_mecha_base_4f = world.get_region("Mecha Base - 4F")
        map_mecha_base_top_floor = world.get_region("Mecha Base - Top Floor")
        map_mecha_robo_cube = world.get_region("Mecha Robo Cube")
        map_mechat_crash_site = world.get_region("Mechat Crash Site")
        map_mechat_dock = world.get_region("Mechat Dock")
        map_mechat_lab = world.get_region("Mechat Lab")
        map_minister_of_states_hall = world.get_region("Minister of State's Hall")
        map_mountain_cube = world.get_region("Mountain Cube")
        map_mr_bederays_house = world.get_region("Mr. Bederay's House")
        map_mural_town = world.get_region("Mural Town")
        map_mural_valley_east = world.get_region("Mural Valley - East")
        map_mural_valley_west = world.get_region("Mural Valley - West")
        map_nenes_fortress_1f_hallway = world.get_region("Nene's Fortress - 1F Hallway")
        map_nenes_fortress_1f_sand_chamber = world.get_region("Nene's Fortress - 1F Sand Chamber")
        map_nenes_fortress_2f_hallway = world.get_region("Nene's Fortress - 2F Hallway")
        map_nenes_fortress_2f_storm_chamber = world.get_region("Nene's Fortress - 2F Storm Chamber")
        map_nenes_fortress_3f_hallway = world.get_region("Nene's Fortress - 3F Hallway")
        map_nenes_fortress_3f_moon_chamber = world.get_region("Nene's Fortress - 3F Moon Chamber")
        map_nenes_fortress_4f_hallway = world.get_region("Nene's Fortress - 4F Hallway")
        map_nenes_fortress_4f_machine_chamber = world.get_region("Nene's Fortress - 4F Machine Chamber")
        map_nenes_fortress_5f_hallway = world.get_region("Nene's Fortress - 5F Hallway")
        map_nenes_fortress_5f_servant_chamber = world.get_region("Nene's Fortress - 5F Servant Chamber")
        map_nenes_fortress_pit = world.get_region("Nene's Fortress - Pit")
        map_nenes_fortress_top_floor = world.get_region("Nene's Fortress - Top Floor")
        map_noluta_village = world.get_region("Noluta Village")
        map_old_ladys_house_1f = world.get_region("Old Lady's House - 1F")
        map_old_ladys_house_2f = world.get_region("Old Lady's House - 2F")
        map_old_mans_house = world.get_region("Old Man's House")
        map_pachess_town = world.get_region("Pachess Town")
        map_pachess_town_underground = world.get_region("Pachess Town - Underground")
        map_pacifists_house = world.get_region("Pacifist's House ")
        map_plantlovers_house_1f = world.get_region("Plant-Lover's House - 1F")
        map_plantlovers_house_basement = world.get_region("Plant-Lover's House - Basement")
        map_primitive_cube = world.get_region("Primitive Cube")
        map_primitive_cube_cauldron_chamber = world.get_region("Primitive Cube - Cauldron Chamber")
        map_primitive_cube_controller_chamber = world.get_region("Primitive Cube - Controller Chamber")
        map_primitive_cube_depths = world.get_region("Primitive Cube - Depths")
        map_primitive_cube_level_1 = world.get_region("Primitive Cube - Level 1")
        map_primitive_cube_level_2 = world.get_region("Primitive Cube - Level 2")
        map_primitive_cube_sanctuary_chamber = world.get_region("Primitive Cube - Sanctuary Chamber")
        map_private_house = world.get_region("Private House")
        map_private_house_village_outskirts = world.get_region("Private House - Village Outskirts")
        map_rare_accessory_shop = world.get_region("Rare Accessory Shop")
        map_rebuilding_garage = world.get_region("Rebuilding Garage")
        map_road_to_jibral = world.get_region("Road to Jibral")
        map_scholars_house = world.get_region("Scholar's House")
        map_sea_cube_deepest_area = world.get_region("Sea Cube - Deepest Area")
        map_sea_cube_hall = world.get_region("Sea Cube - Hall")
        map_sea_cube_level_1 = world.get_region("Sea Cube - Level 1")
        map_sea_cube_level_2 = world.get_region("Sea Cube - Level 2")
        map_sea_cube_level_3 = world.get_region("Sea Cube - Level 3")
        map_senior_ministers_hall = world.get_region("Senior Minister's Hall")
        map_shady_room = world.get_region("Shady Room")
        map_sheep_tribe_camp_forest = world.get_region("Sheep Tribe Camp - Forest")
        map_sheep_tribe_camp_lal_mountains = world.get_region("Sheep Tribe Camp - Lal Mountains")
        map_sheep_tribe_camp_wilderness = world.get_region("Sheep Tribe Camp - Wilderness")
        map_shop = world.get_region("Shop")
        map_shus_house = world.get_region("Shu's House")
        map_small_house = world.get_region("Small House")
        map_soldiers_waiting_quarters = world.get_region("Soldiers' Waiting Quarters")
        map_spell_shop = world.get_region("Spell Shop")
        map_spell_and_accessory_shop = world.get_region("Spell and Accessory Shop")
        map_surasuras_friends_house = world.get_region("Sura-Sura's Friend's House")
        map_talta_village = world.get_region("Talta Village")
        map_talta_village_camp = world.get_region("Talta Village Camp")
        map_tent = world.get_region("Tent")
        map_town_hall = world.get_region("Town Hall")
        map_treasure_storehouse = world.get_region("Treasure Storehouse")
        map_treasure_storehouse_1b = world.get_region("Treasure Storehouse - 1B")
        map_treasure_storehouse_2b = world.get_region("Treasure Storehouse - 2B")
        map_underground_river = world.get_region("Underground River")
        map_undersea_caverns = world.get_region("Undersea Caverns")
        map_upper_mecha_base_1f = world.get_region("Upper Mecha Base - 1F")
        map_upper_mecha_base_2f = world.get_region("Upper Mecha Base - 2F")
        map_upper_mecha_base_3f = world.get_region("Upper Mecha Base - 3F")
        map_upper_mecha_base_4f = world.get_region("Upper Mecha Base - 4F")
        map_upper_mecha_base_top_floor = world.get_region("Upper Mecha Base - Top Floor")
        map_vase_workshop = world.get_region("Vase Workshop")
        map_village_chiefs_house_1f = world.get_region("Village Chief's House - 1F")
        map_village_chiefs_house_basement = world.get_region("Village Chief's House - Basement")
        map_village_cube = world.get_region("Village Cube")
        map_waiting_room_1f = world.get_region("Waiting Room - 1F")
        map_waiting_room_2f = world.get_region("Waiting Room - 2F")
        map_wire_highlands = world.get_region("Wire Highlands")
        map_world_canyon_east = world.get_region("World - Canyon - East")
        map_world_canyon_west = world.get_region("World - Canyon - West")
        map_world_cliff_road = world.get_region("World - Cliff Road")
        map_world_coastal_road = world.get_region("World - Coastal Road")
        map_world_devour_forest = world.get_region("World - Devour Forest")
        map_world_eastern_deserted_island = world.get_region("World - Eastern Deserted Island")
        map_world_eastern_jibral_plains = world.get_region("World - Eastern Jibral Plains")
        map_world_eastern_lot_wilderness = world.get_region("World - Eastern Lot Wilderness ")
        map_world_exile_forest = world.get_region("World - Exile Forest")
        map_world_exile_forest_north = world.get_region("World - Exile Forest - North")
        map_world_giant_ice_mountains = world.get_region("World - Giant Ice Mountains")
        map_world_giant_snow_fields = world.get_region("World - Giant Snow Fields")
        map_world_great_desert = world.get_region("World - Great Desert")
        map_world_gul_highlands = world.get_region("World - Gul Highlands")
        map_world_gul_mountains = world.get_region("World - Gul Mountains")
        map_world_heavy_snow_mountains = world.get_region("World - Heavy Snow Mountains")
        map_world_island_of_the_dead = world.get_region("World - Island of the Dead")
        map_world_jibral_highlands = world.get_region("World - Jibral Highlands")
        map_world_jibral_mountains = world.get_region("World - Jibral Mountains")
        map_world_lago_village_south = world.get_region("World - Lago Village - South")
        map_world_lal_highlands = world.get_region("World - Lal Highlands")
        map_world_laser_field = world.get_region("World - Laser Field")
        map_world_mechat_dock = world.get_region("World - Mechat Dock")
        map_world_mural_valley = world.get_region("World - Mural Valley")
        map_world_near_alumaru_village = world.get_region("World - Near Alumaru Village")
        map_world_near_ancient_prison = world.get_region("World - Near Ancient Prison")
        map_world_near_ancient_ruins_forest = world.get_region("World - Near Ancient Ruins - Forest")
        map_world_near_aurora_ruins = world.get_region("World - Near Aurora Ruins")
        map_world_near_devour_village = world.get_region("World - Near Devour Village")
        map_world_near_exile_forest = world.get_region("World - Near Exile Forest")
        map_world_near_jibral_castle = world.get_region("World - Near Jibral Castle")
        map_world_near_kelaso_village = world.get_region("World - Near Kelaso Village")
        map_world_near_lago_village = world.get_region("World - Near Lago Village")
        map_world_near_mechat_crash_site = world.get_region("World - Near Mechat Crash Site")
        map_world_near_noluta_village = world.get_region("World - Near Noluta Village")
        map_world_near_pachess_town = world.get_region("World - Near Pachess Town")
        map_world_near_slender_rock = world.get_region("World - Near Slender Rock")
        map_world_near_talta_village = world.get_region("World - Near Talta Village")
        map_world_noluta_village_west = world.get_region("World - Noluta Village - West")
        map_world_northern_giant_ice_fields = world.get_region("World - Northern Giant Ice Fields")
        map_world_northern_jibral_plains = world.get_region("World - Northern Jibral Plains")
        map_world_northern_lal_mountains = world.get_region("World - Northern Lal Mountains")
        map_world_pachess_plateau = world.get_region("World - Pachess Plateau ")
        map_world_road_to_jibral = world.get_region("World - Road to Jibral")
        map_world_sea = world.get_region("World - Sea")
        map_world_southern_deserted_island = world.get_region("World - Southern Deserted Island")
        map_world_southern_giant_ice_fields = world.get_region("World - Southern Giant Ice Fields")
        map_world_southern_jibral_plains = world.get_region("World - Southern Jibral Plains")
        map_world_southern_lal_mountains = world.get_region("World - Southern Lal Mountains")
        map_world_southwestern_deserted_island = world.get_region("World - Southwestern Deserted Island")
        map_world_talta_mountains = world.get_region("World - Talta Mountains")
        map_world_western_deserted_island = world.get_region("World - Western Deserted Island")
        map_world_western_jibral_plains = world.get_region("World - Western Jibral Plains")
        map_world_western_lot_wilderness = world.get_region("World - Western Lot Wilderness ")
        map_world_wetlands = world.get_region("World - Wetlands")
        map_world_wire_highlands = world.get_region("World - Wire Highlands")
        map_young_couples_house = world.get_region("Young Couple's House")
        map_zolas_quarters = world.get_region("Zola's Quarters")

        # General Store - 1F
        map_general_store_1f.connect(map_general_store_2f, "General Store - 1F to General Store - 2F")
        map_general_store_1f.connect(map_baroy_town, "General Store - 1F to Baroy Town")

        # Flying Fortress - 1F
        map_flying_fortress_1f.connect(map_flying_fortress_2f, "Flying Fortress - 1F to Flying Fortress - 2F")

        # Elder's House
        map_elders_house.connect(map_pachess_town, "Elder's House to Pachess Town")

        # Ancient Hospital Ruins - 2F
        map_ancient_hospital_ruins_2f.connect(map_ancient_hospital_ruins_1f, "Ancient Hospital Ruins - 2F to Ancient Hospital Ruins - 1F")
        map_ancient_hospital_ruins_2f.connect(map_head_doctors_room, "Ancient Hospital Ruins - 2F to Head Doctor's Room")
        map_ancient_hospital_ruins_2f.connect(map_ancient_hospital_ruins_3f, "Ancient Hospital Ruins - 2F to Ancient Hospital Ruins - 3F")

        # Sheep Tribe Camp - Lal Mountains
        map_sheep_tribe_camp_lal_mountains.connect(map_world_lal_highlands, "Sheep Tribe Camp - Lal Mountains to World - Lal Highlands")

        # Nene's Fortress - 5F Hallway
        map_nenes_fortress_5f_hallway.connect(map_nenes_fortress_5f_servant_chamber, "Nene's Fortress - 5F Hallway to Nene's Fortress - 5F Servant Chamber")

        # World - Southern Jibral Plains
        map_world_southern_jibral_plains.connect(map_world_eastern_jibral_plains, "World - Southern Jibral Plains to World - Eastern Jibral Plains")
        map_world_southern_jibral_plains.connect(map_world_jibral_mountains, "World - Southern Jibral Plains to World - Jibral Mountains")
        map_world_southern_jibral_plains.connect(map_world_near_jibral_castle, "World - Southern Jibral Plains to World - Near Jibral Castle")

        # Sheep Tribe Camp - Forest
        map_sheep_tribe_camp_forest.connect(map_world_island_of_the_dead, "Sheep Tribe Camp - Forest to World - Island of the Dead")

        # Ancient Hospital Ruins - 3F
        map_ancient_hospital_ruins_3f.connect(map_ancient_hospital_ruins_2f, "Ancient Hospital Ruins - 3F to Ancient Hospital Ruins - 2F")
        map_ancient_hospital_ruins_3f.connect(map_ancient_hospital_ruins_hall, "Ancient Hospital Ruins - 3F to Ancient Hospital Ruins - Hall")
        map_ancient_hospital_ruins_3f.connect(map_ancient_hospital_ruins_1f, "Ancient Hospital Ruins - 3F to Ancient Hospital Ruins - 1F")

        # World - Mural Valley
        map_world_mural_valley.connect(map_world_road_to_jibral, "World - Mural Valley to World - Road to Jibral")
        map_world_mural_valley.connect(map_world_jibral_mountains, "World - Mural Valley to World - Jibral Mountains")
        map_world_mural_valley.connect(map_world_near_talta_village, "World - Mural Valley to World - Near Talta Village")
        map_world_mural_valley.connect(map_mural_valley_west, "World - Mural Valley to Mural Valley - West")
        map_world_mural_valley.connect(map_world_talta_mountains, "World - Mural Valley to World - Talta Mountains")

        # Nene's Fortress - Top Floor
        map_nenes_fortress_top_floor.connect(map_old_ladys_house_2f, "Nene's Fortress - Top Floor to Old Lady's House - 2F")

        # World - Eastern Jibral Plains
        map_world_eastern_jibral_plains.connect(map_world_cliff_road, "World - Eastern Jibral Plains to World - Cliff Road")
        map_world_eastern_jibral_plains.connect(map_world_northern_jibral_plains, "World - Eastern Jibral Plains to World - Northern Jibral Plains")
        map_world_eastern_jibral_plains.connect(map_world_jibral_mountains, "World - Eastern Jibral Plains to World - Jibral Mountains")
        map_world_eastern_jibral_plains.connect(map_world_sea, "World - Eastern Jibral Plains to World - Sea")
        map_world_eastern_jibral_plains.connect(map_world_southern_jibral_plains, "World - Eastern Jibral Plains to World - Southern Jibral Plains")
        map_world_eastern_jibral_plains.connect(map_world_near_jibral_castle, "World - Eastern Jibral Plains to World - Near Jibral Castle")

        # World - Noluta Village - West
        map_world_noluta_village_west.connect(map_world_heavy_snow_mountains, "World - Noluta Village - West to World - Heavy Snow Mountains")
        map_world_noluta_village_west.connect(map_world_near_noluta_village, "World - Noluta Village - West to World - Near Noluta Village")
        map_world_noluta_village_west.connect(map_world_sea, "World - Noluta Village - West to World - Sea")
        map_world_noluta_village_west.connect(map_world_northern_lal_mountains, "World - Noluta Village - West to World - Northern Lal Mountains")
        map_world_noluta_village_west.connect(map_world_near_kelaso_village, "World - Noluta Village - West to World - Near Kelaso Village")

        # Sea Cube - Level 3
        map_sea_cube_level_3.connect(map_sea_cube_level_2, "Sea Cube - Level 3 to Sea Cube - Level 2")
        map_sea_cube_level_3.connect(map_sea_cube_deepest_area, "Sea Cube - Level 3 to Sea Cube - Deepest Area")

        # Nene's Fortress - 4F Machine Chamber
        map_nenes_fortress_4f_machine_chamber.connect(map_nenes_fortress_5f_hallway, "Nene's Fortress - 4F Machine Chamber to Nene's Fortress - 5F Hallway")
        map_nenes_fortress_4f_machine_chamber.connect(map_nenes_fortress_4f_hallway, "Nene's Fortress - 4F Machine Chamber to Nene's Fortress - 4F Hallway")

        # Rare Accessory Shop
        map_rare_accessory_shop.connect(map_jibral_castle_town, "Rare Accessory Shop to Jibral Castle Town")
        map_rare_accessory_shop.connect(map_inn_2f, "Rare Accessory Shop to Inn - 2F")

        # Kelaso Village
        map_kelaso_village.connect(map_world_near_kelaso_village, "Kelaso Village to World - Near Kelaso Village")
        map_kelaso_village.connect(map_kelaso_lodge, "Kelaso Village to Kelaso Lodge")

        # Inn - 2F
        map_inn_2f.connect(map_inn_1f, "Inn - 2F to Inn - 1F")
        map_inn_2f.connect(map_jibral_castle_inner_courtyard, "Inn - 2F to Jibral Castle - Inner Courtyard ")
        map_inn_2f.connect(map_inn_2f, "Inn - 2F to Inn - 2F")
        map_inn_2f.connect(map_world_northern_jibral_plains, "Inn - 2F to World - Northern Jibral Plains")

        # Lago Village
        map_lago_village.connect(map_marumaros_house_basement, "Lago Village to Marumaro's House - Basement")
        map_lago_village.connect(map_town_hall, "Lago Village to Town Hall")
        map_lago_village.connect(map_young_couples_house, "Lago Village to Young Couple's House")
        map_lago_village.connect(map_village_chiefs_house_1f, "Lago Village to Village Chief's House - 1F")
        map_lago_village.connect(map_plantlovers_house_1f, "Lago Village to Plant-Lover's House - 1F")
        map_lago_village.connect(map_item_shop, "Lago Village to Item Shop")
        map_lago_village.connect(map_world_near_lago_village, "Lago Village to World - Near Lago Village")
        map_lago_village.connect(map_accessory_shop, "Lago Village to Accessory Shop")
        map_lago_village.connect(map_marumaros_house_1f, "Lago Village to Marumaro's House - 1F")
        map_lago_village.connect(map_old_mans_house, "Lago Village to Old Man's House")
        map_lago_village.connect(map_drill_machine_1f, "Lago Village to Drill Machine - 1F")
        map_lago_village.connect(map_undersea_caverns, "Lago Village to Undersea Caverns")

        # Baroy Town - Temple
        map_baroy_town_temple.connect(map_baroy_town, "Baroy Town - Temple to Baroy Town")
        map_baroy_town_temple.connect(map_wire_highlands, "Baroy Town - Temple to Wire Highlands")
        map_baroy_town_temple.connect(map_baroy_town_temple_basement, "Baroy Town - Temple to Baroy Town - Temple Basement")

        # World - Near Jibral Castle
        map_world_near_jibral_castle.connect(map_world_northern_jibral_plains, "World - Near Jibral Castle to World - Northern Jibral Plains")
        map_world_near_jibral_castle.connect(map_world_jibral_mountains, "World - Near Jibral Castle to World - Jibral Mountains")
        map_world_near_jibral_castle.connect(map_world_eastern_jibral_plains, "World - Near Jibral Castle to World - Eastern Jibral Plains")
        map_world_near_jibral_castle.connect(map_world_southern_jibral_plains, "World - Near Jibral Castle to World - Southern Jibral Plains")
        map_world_near_jibral_castle.connect(map_world_western_jibral_plains, "World - Near Jibral Castle to World - Western Jibral Plains")

        # Cube Worlds
        map_cube_worlds.connect(map_primitive_cube, "Cube Worlds to Primitive Cube")
        map_cube_worlds.connect(map_mecha_robo_cube, "Cube Worlds to Mecha Robo Cube")
        map_cube_worlds.connect(map_downloadable_content_map, "Cube Worlds to Downloadable Content Map")

        # Primitive Cube - Controller Chamber
        map_primitive_cube_controller_chamber.connect(map_mountain_cube, "Primitive Cube - Controller Chamber to Mountain Cube")

        # World - Near Lago Village
        map_world_near_lago_village.connect(map_world_western_lot_wilderness, "World - Near Lago Village to World - Western Lot Wilderness ")
        map_world_near_lago_village.connect(map_world_lago_village_south, "World - Near Lago Village to World - Lago Village - South")
        map_world_near_lago_village.connect(map_lago_village, "World - Near Lago Village to Lago Village")
        map_world_near_lago_village.connect(map_world_sea, "World - Near Lago Village to World - Sea")

        # Forest of the Dead
        map_forest_of_the_dead.connect(map_forest_of_the_dead, "Forest of the Dead to Forest of the Dead")
        map_forest_of_the_dead.connect(map_world_island_of_the_dead, "Forest of the Dead to World - Island of the Dead")

        # World - Pachess Plateau 
        map_world_pachess_plateau.connect(map_world_near_pachess_town, "World - Pachess Plateau  to World - Near Pachess Town")
        map_world_pachess_plateau.connect(map_world_giant_ice_mountains, "World - Pachess Plateau  to World - Giant Ice Mountains")
        map_world_pachess_plateau.connect(map_world_wire_highlands, "World - Pachess Plateau  to World - Wire Highlands")
        map_world_pachess_plateau.connect(map_pachess_town_underground, "World - Pachess Plateau  to Pachess Town - Underground")
        map_world_pachess_plateau.connect(map_world_sea, "World - Pachess Plateau  to World - Sea")
        map_world_pachess_plateau.connect(map_world_canyon_east, "World - Pachess Plateau  to World - Canyon - East")
        map_world_pachess_plateau.connect(map_world_laser_field, "World - Pachess Plateau  to World - Laser Field")

        # World - Lal Highlands
        map_world_lal_highlands.connect(map_world_northern_lal_mountains, "World - Lal Highlands to World - Northern Lal Mountains")
        map_world_lal_highlands.connect(map_world_mechat_dock, "World - Lal Highlands to World - Mechat Dock")
        map_world_lal_highlands.connect(map_world_southern_lal_mountains, "World - Lal Highlands to World - Southern Lal Mountains")
        map_world_lal_highlands.connect(map_sheep_tribe_camp_lal_mountains, "World - Lal Highlands to Sheep Tribe Camp - Lal Mountains")

        # World - Gul Highlands
        map_world_gul_highlands.connect(map_world_eastern_lot_wilderness, "World - Gul Highlands to World - Eastern Lot Wilderness ")
        map_world_gul_highlands.connect(map_world_sea, "World - Gul Highlands to World - Sea")
        map_world_gul_highlands.connect(map_world_near_ancient_ruins_forest, "World - Gul Highlands to World - Near Ancient Ruins - Forest")
        map_world_gul_highlands.connect(map_world_near_ancient_prison, "World - Gul Highlands to World - Near Ancient Prison")
        map_world_gul_highlands.connect(map_world_southern_giant_ice_fields, "World - Gul Highlands to World - Southern Giant Ice Fields")
        map_world_gul_highlands.connect(map_world_canyon_east, "World - Gul Highlands to World - Canyon - East")
        map_world_gul_highlands.connect(map_world_canyon_west, "World - Gul Highlands to World - Canyon - West")
        map_world_gul_highlands.connect(map_world_gul_mountains, "World - Gul Highlands to World - Gul Mountains")

        # Waiting Room - 1F
        map_waiting_room_1f.connect(map_baroy_town, "Waiting Room - 1F to Baroy Town")
        map_waiting_room_1f.connect(map_waiting_room_2f, "Waiting Room - 1F to Waiting Room - 2F")

        # Primitive Cube - Depths
        map_primitive_cube_depths.connect(map_primitive_cube_depths, "Primitive Cube - Depths to Primitive Cube - Depths")
        map_primitive_cube_depths.connect(map_primitive_cube_controller_chamber, "Primitive Cube - Depths to Primitive Cube - Controller Chamber")

        # Guest Quarters
        map_guest_quarters.connect(map_jibral_castle_3f_hallway, "Guest Quarters to Jibral Castle - 3F Hallway")

        # Young Couple's House
        map_young_couples_house.connect(map_lago_village, "Young Couple's House to Lago Village")

        # Flying Fortress - Engine Room 5
        map_flying_fortress_engine_room_5.connect(map_flying_fortress_dock, "Flying Fortress - Engine Room 5 to Flying Fortress - Dock")
        map_flying_fortress_engine_room_5.connect(map_flying_fortress_warp_device_hall, "Flying Fortress - Engine Room 5 to Flying Fortress - Warp Device Hall")

        # Mountain Cube
        map_mountain_cube.connect(map_castle_cube, "Mountain Cube to Castle Cube")

        # Drill Machine - 3F
        map_drill_machine_3f.connect(map_drill_machine_2f, "Drill Machine - 3F to Drill Machine - 2F")
        map_drill_machine_3f.connect(map_drill_machine_cockpit, "Drill Machine - 3F to Drill Machine - Cockpit")

        # Flying Fortress
        map_flying_fortress.connect(map_flying_fortress, "Flying Fortress to Flying Fortress")
        map_flying_fortress.connect(map_mechat_crash_site, "Flying Fortress to Mechat Crash Site")
        map_flying_fortress.connect(map_flying_fortress_2f, "Flying Fortress to Flying Fortress - 2F")

        # Item Shop
        map_item_shop.connect(map_lago_village, "Item Shop to Lago Village")
        map_item_shop.connect(map_talta_village, "Item Shop to Talta Village")
        map_item_shop.connect(map_jibral_castle_town, "Item Shop to Jibral Castle Town")
        map_item_shop.connect(map_pachess_town, "Item Shop to Pachess Town")
        map_item_shop.connect(map_accessory_shop, "Item Shop to Accessory Shop")
        map_item_shop.connect(map_noluta_village, "Item Shop to Noluta Village")

        # Scholar's House
        map_scholars_house.connect(map_alumaru_village, "Scholar's House to Alumaru Village")

        # World - Giant Ice Mountains
        map_world_giant_ice_mountains.connect(map_world_near_pachess_town, "World - Giant Ice Mountains to World - Near Pachess Town")
        map_world_giant_ice_mountains.connect(map_world_pachess_plateau, "World - Giant Ice Mountains to World - Pachess Plateau ")
        map_world_giant_ice_mountains.connect(map_world_heavy_snow_mountains, "World - Giant Ice Mountains to World - Heavy Snow Mountains")
        map_world_giant_ice_mountains.connect(map_world_near_aurora_ruins, "World - Giant Ice Mountains to World - Near Aurora Ruins")
        map_world_giant_ice_mountains.connect(map_world_sea, "World - Giant Ice Mountains to World - Sea")
        map_world_giant_ice_mountains.connect(map_world_northern_giant_ice_fields, "World - Giant Ice Mountains to World - Northern Giant Ice Fields")
        map_world_giant_ice_mountains.connect(map_world_canyon_west, "World - Giant Ice Mountains to World - Canyon - West")
        map_world_giant_ice_mountains.connect(map_world_near_kelaso_village, "World - Giant Ice Mountains to World - Near Kelaso Village")

        # Jibral Castle Town - Bell Tower
        map_jibral_castle_town_bell_tower.connect(map_jibral_castle_1f_great_hall, "Jibral Castle Town - Bell Tower to Jibral Castle - 1F Great Hall")
        map_jibral_castle_town_bell_tower.connect(map_cafe_jibral, "Jibral Castle Town - Bell Tower to Cafe Jibral")
        map_jibral_castle_town_bell_tower.connect(map_jibral_castle_town, "Jibral Castle Town - Bell Tower to Jibral Castle Town")

        # World - Western Deserted Island
        map_world_western_deserted_island.connect(map_world_wetlands, "World - Western Deserted Island to World - Wetlands")
        map_world_western_deserted_island.connect(map_world_sea, "World - Western Deserted Island to World - Sea")

        # World - Southern Deserted Island
        map_world_southern_deserted_island.connect(map_world_sea, "World - Southern Deserted Island to World - Sea")

        # Spell Shop
        map_spell_shop.connect(map_devour_village, "Spell Shop to Devour Village")

        # Primitive Cube - Cauldron Chamber
        map_primitive_cube_cauldron_chamber.connect(map_primitive_cube_level_2, "Primitive Cube - Cauldron Chamber to Primitive Cube - Level 2")
        map_primitive_cube_cauldron_chamber.connect(map_primitive_cube_sanctuary_chamber, "Primitive Cube - Cauldron Chamber to Primitive Cube - Sanctuary Chamber")
        map_primitive_cube_cauldron_chamber.connect(map_primitive_cube_depths, "Primitive Cube - Cauldron Chamber to Primitive Cube - Depths")

        # Upper Mecha Base - Top Floor
        map_upper_mecha_base_top_floor.connect(map_upper_mecha_base_4f, "Upper Mecha Base - Top Floor to Upper Mecha Base - 4F")

        # Plant-Lover's House - Basement
        map_plantlovers_house_basement.connect(map_plantlovers_house_1f, "Plant-Lover's House - Basement to Plant-Lover's House - 1F")

        # Devour Village
        map_devour_village.connect(map_private_house, "Devour Village to Private House")
        map_devour_village.connect(map_item_and_accessory_shop, "Devour Village to Item and Accessory Shop")
        map_devour_village.connect(map_world_near_devour_village, "Devour Village to World - Near Devour Village")
        map_devour_village.connect(map_devour_village, "Devour Village to Devour Village")
        map_devour_village.connect(map_spell_shop, "Devour Village to Spell Shop")
        map_devour_village.connect(map_private_house_village_outskirts, "Devour Village to Private House - Village Outskirts")
        map_devour_village.connect(map_old_ladys_house_1f, "Devour Village to Old Lady's House - 1F")
        map_devour_village.connect(map_old_ladys_house_2f, "Devour Village to Old Lady's House - 2F")
        map_devour_village.connect(map_inn, "Devour Village to Inn")

        # World - Western Lot Wilderness 
        map_world_western_lot_wilderness.connect(map_world_lago_village_south, "World - Western Lot Wilderness  to World - Lago Village - South")
        map_world_western_lot_wilderness.connect(map_world_eastern_lot_wilderness, "World - Western Lot Wilderness  to World - Eastern Lot Wilderness ")
        map_world_western_lot_wilderness.connect(map_drill_machine, "World - Western Lot Wilderness  to Drill Machine")
        map_world_western_lot_wilderness.connect(map_world_sea, "World - Western Lot Wilderness  to World - Sea")
        map_world_western_lot_wilderness.connect(map_world_near_lago_village, "World - Western Lot Wilderness  to World - Near Lago Village")

        # World - Southwestern Deserted Island
        map_world_southwestern_deserted_island.connect(map_world_sea, "World - Southwestern Deserted Island to World - Sea")

        # World - Near Noluta Village
        map_world_near_noluta_village.connect(map_noluta_village, "World - Near Noluta Village to Noluta Village")
        map_world_near_noluta_village.connect(map_world_noluta_village_west, "World - Near Noluta Village to World - Noluta Village - West")
        map_world_near_noluta_village.connect(map_world_heavy_snow_mountains, "World - Near Noluta Village to World - Heavy Snow Mountains")
        map_world_near_noluta_village.connect(map_world_giant_snow_fields, "World - Near Noluta Village to World - Giant Snow Fields")
        map_world_near_noluta_village.connect(map_world_northern_lal_mountains, "World - Near Noluta Village to World - Northern Lal Mountains")

        # Shu's House
        map_shus_house.connect(map_talta_village, "Shu's House to Talta Village")

        # Kitchen
        map_kitchen.connect(map_jibral_castle_1f_great_hall, "Kitchen to Jibral Castle - 1F Great Hall")

        # Laser-Control Facility
        map_lasercontrol_facility.connect(map_pachess_town, "Laser-Control Facility to Pachess Town")
        map_lasercontrol_facility.connect(map_pachess_town_underground, "Laser-Control Facility to Pachess Town - Underground")

        # Wire Highlands
        map_wire_highlands.connect(map_ancient_prison_moat, "Wire Highlands to Ancient Prison - Moat")
        map_wire_highlands.connect(map_ancient_factory, "Wire Highlands to Ancient Factory")
        map_wire_highlands.connect(map_world_wire_highlands, "Wire Highlands to World - Wire Highlands")
        map_wire_highlands.connect(map_baroy_town_temple, "Wire Highlands to Baroy Town - Temple")

        # World - Gul Mountains
        map_world_gul_mountains.connect(map_world_wire_highlands, "World - Gul Mountains to World - Wire Highlands")
        map_world_gul_mountains.connect(map_world_jibral_highlands, "World - Gul Mountains to World - Jibral Highlands")
        map_world_gul_mountains.connect(map_world_near_ancient_prison, "World - Gul Mountains to World - Near Ancient Prison")
        map_world_gul_mountains.connect(map_world_near_ancient_ruins_forest, "World - Gul Mountains to World - Near Ancient Ruins - Forest")
        map_world_gul_mountains.connect(map_gul_mountains, "World - Gul Mountains to Gul Mountains")
        map_world_gul_mountains.connect(map_world_jibral_mountains, "World - Gul Mountains to World - Jibral Mountains")
        map_world_gul_mountains.connect(map_world_gul_highlands, "World - Gul Mountains to World - Gul Highlands")
        map_world_gul_mountains.connect(map_world_near_talta_village, "World - Gul Mountains to World - Near Talta Village")
        map_world_gul_mountains.connect(map_world_western_jibral_plains, "World - Gul Mountains to World - Western Jibral Plains")

        # Jeelala's Manor
        map_jeelalas_manor.connect(map_treasure_storehouse, "Jeelala's Manor to Treasure Storehouse")
        map_jeelalas_manor.connect(map_alumaru_village, "Jeelala's Manor to Alumaru Village")

        # Lot Wilderness - East
        map_lot_wilderness_east.connect(map_world_near_mechat_crash_site, "Lot Wilderness - East to World - Near Mechat Crash Site")
        map_lot_wilderness_east.connect(map_sheep_tribe_camp_wilderness, "Lot Wilderness - East to Sheep Tribe Camp - Wilderness")

        # Nene's Fortress - 2F Hallway
        map_nenes_fortress_2f_hallway.connect(map_nenes_fortress_2f_storm_chamber, "Nene's Fortress - 2F Hallway to Nene's Fortress - 2F Storm Chamber")

        # Mecha Base - 2F
        map_mecha_base_2f.connect(map_mecha_base_1f, "Mecha Base - 2F to Mecha Base - 1F")
        map_mecha_base_2f.connect(map_mecha_base_3f, "Mecha Base - 2F to Mecha Base - 3F")

        # Spell and Accessory Shop
        map_spell_and_accessory_shop.connect(map_jibral_castle_town, "Spell and Accessory Shop to Jibral Castle Town")
        map_spell_and_accessory_shop.connect(map_noluta_village, "Spell and Accessory Shop to Noluta Village")

        # Blademasters' Waiting Quarters
        map_blademasters_waiting_quarters.connect(map_jibral_castle_2f_hallway, "Blademasters' Waiting Quarters to Jibral Castle - 2F Hallway")

        # Talta Village Camp
        map_talta_village_camp.connect(map_tent, "Talta Village Camp to Tent")
        map_talta_village_camp.connect(map_road_to_jibral, "Talta Village Camp to Road to Jibral")
        map_talta_village_camp.connect(map_item_merchants_tent, "Talta Village Camp to Item Merchant's Tent")
        map_talta_village_camp.connect(map_jiros_family_tent, "Talta Village Camp to Jiro's Family Tent")

        # Kluke's House - 1F
        map_klukes_house_1f.connect(map_talta_village, "Kluke's House - 1F to Talta Village")
        map_klukes_house_1f.connect(map_klukes_house_2f, "Kluke's House - 1F to Kluke's House - 2F")

        # Nene's Fortress - 2F Storm Chamber
        map_nenes_fortress_2f_storm_chamber.connect(map_nenes_fortress_2f_hallway, "Nene's Fortress - 2F Storm Chamber to Nene's Fortress - 2F Hallway")
        map_nenes_fortress_2f_storm_chamber.connect(map_nenes_fortress_3f_hallway, "Nene's Fortress - 2F Storm Chamber to Nene's Fortress - 3F Hallway")

        # Jibral Castle - Basement Hallway
        map_jibral_castle_basement_hallway.connect(map_mechat_lab, "Jibral Castle - Basement Hallway to Mechat Lab")
        map_jibral_castle_basement_hallway.connect(map_jibral_castle_1f_great_hall, "Jibral Castle - Basement Hallway to Jibral Castle - 1F Great Hall")
        map_jibral_castle_basement_hallway.connect(map_lounge, "Jibral Castle - Basement Hallway to Lounge")
        map_jibral_castle_basement_hallway.connect(map_soldiers_waiting_quarters, "Jibral Castle - Basement Hallway to Soldiers' Waiting Quarters")

        # World - Jibral Mountains
        map_world_jibral_mountains.connect(map_world_road_to_jibral, "World - Jibral Mountains to World - Road to Jibral")
        map_world_jibral_mountains.connect(map_world_cliff_road, "World - Jibral Mountains to World - Cliff Road")
        map_world_jibral_mountains.connect(map_world_near_alumaru_village, "World - Jibral Mountains to World - Near Alumaru Village")
        map_world_jibral_mountains.connect(map_world_exile_forest, "World - Jibral Mountains to World - Exile Forest")
        map_world_jibral_mountains.connect(map_world_sea, "World - Jibral Mountains to World - Sea")
        map_world_jibral_mountains.connect(map_world_coastal_road, "World - Jibral Mountains to World - Coastal Road")
        map_world_jibral_mountains.connect(map_world_eastern_jibral_plains, "World - Jibral Mountains to World - Eastern Jibral Plains")
        map_world_jibral_mountains.connect(map_world_near_exile_forest, "World - Jibral Mountains to World - Near Exile Forest")
        map_world_jibral_mountains.connect(map_world_southern_jibral_plains, "World - Jibral Mountains to World - Southern Jibral Plains")
        map_world_jibral_mountains.connect(map_world_near_jibral_castle, "World - Jibral Mountains to World - Near Jibral Castle")
        map_world_jibral_mountains.connect(map_world_western_jibral_plains, "World - Jibral Mountains to World - Western Jibral Plains")
        map_world_jibral_mountains.connect(map_world_mural_valley, "World - Jibral Mountains to World - Mural Valley")
        map_world_jibral_mountains.connect(map_world_near_talta_village, "World - Jibral Mountains to World - Near Talta Village")
        map_world_jibral_mountains.connect(map_world_gul_mountains, "World - Jibral Mountains to World - Gul Mountains")

        # Drill Machine
        map_drill_machine.connect(map_drill_machine_1f, "Drill Machine to Drill Machine - 1F")
        map_drill_machine.connect(map_world_eastern_lot_wilderness, "Drill Machine to World - Eastern Lot Wilderness ")

        # World - Canyon - West
        map_world_canyon_west.connect(map_world_near_pachess_town, "World - Canyon - West to World - Near Pachess Town")
        map_world_canyon_west.connect(map_world_giant_ice_mountains, "World - Canyon - West to World - Giant Ice Mountains")
        map_world_canyon_west.connect(map_world_near_slender_rock, "World - Canyon - West to World - Near Slender Rock")
        map_world_canyon_west.connect(map_world_southern_giant_ice_fields, "World - Canyon - West to World - Southern Giant Ice Fields")
        map_world_canyon_west.connect(map_world_northern_giant_ice_fields, "World - Canyon - West to World - Northern Giant Ice Fields")
        map_world_canyon_west.connect(map_world_gul_highlands, "World - Canyon - West to World - Gul Highlands")
        map_world_canyon_west.connect(map_world_canyon_east, "World - Canyon - West to World - Canyon - East")

        # World - Near Pachess Town
        map_world_near_pachess_town.connect(map_world_pachess_plateau, "World - Near Pachess Town to World - Pachess Plateau ")
        map_world_near_pachess_town.connect(map_world_giant_ice_mountains, "World - Near Pachess Town to World - Giant Ice Mountains")
        map_world_near_pachess_town.connect(map_world_near_slender_rock, "World - Near Pachess Town to World - Near Slender Rock")
        map_world_near_pachess_town.connect(map_pachess_town, "World - Near Pachess Town to Pachess Town")
        map_world_near_pachess_town.connect(map_world_canyon_east, "World - Near Pachess Town to World - Canyon - East")
        map_world_near_pachess_town.connect(map_world_canyon_west, "World - Near Pachess Town to World - Canyon - West")

        # General Store
        map_general_store.connect(map_kelaso_village_underground, "General Store to Kelaso Village - Underground")

        # Mechat Dock
        map_mechat_dock.connect(map_world_mechat_dock, "Mechat Dock to World - Mechat Dock")

        # World - Near Slender Rock
        map_world_near_slender_rock.connect(map_world_canyon_east, "World - Near Slender Rock to World - Canyon - East")
        map_world_near_slender_rock.connect(map_world_near_pachess_town, "World - Near Slender Rock to World - Near Pachess Town")
        map_world_near_slender_rock.connect(map_world_canyon_west, "World - Near Slender Rock to World - Canyon - West")

        # Alumaru Village
        map_alumaru_village.connect(map_shop, "Alumaru Village to Shop")
        map_alumaru_village.connect(map_scholars_house, "Alumaru Village to Scholar's House")
        map_alumaru_village.connect(map_world_near_alumaru_village, "Alumaru Village to World - Near Alumaru Village")
        map_alumaru_village.connect(map_jeelalas_manor, "Alumaru Village to Jeelala's Manor")
        map_alumaru_village.connect(map_treasure_storehouse_1b, "Alumaru Village to Treasure Storehouse - 1B")
        map_alumaru_village.connect(map_inn_1f, "Alumaru Village to Inn - 1F")
        map_alumaru_village.connect(map_surasuras_friends_house, "Alumaru Village to Sura-Sura's Friend's House")

        # Road to Jibral
        map_road_to_jibral.connect(map_world_western_jibral_plains, "Road to Jibral to World - Western Jibral Plains")
        map_road_to_jibral.connect(map_mural_valley_east, "Road to Jibral to Mural Valley - East")
        map_road_to_jibral.connect(map_talta_village_camp, "Road to Jibral to Talta Village Camp")
        map_road_to_jibral.connect(map_world_coastal_road, "Road to Jibral to World - Coastal Road")
        map_road_to_jibral.connect(map_jibral_castle_town_castle_gate, "Road to Jibral to Jibral Castle Town - Castle Gate")

        # Mural Valley - West
        map_mural_valley_west.connect(map_world_mural_valley, "Mural Valley - West to World - Mural Valley")
        map_mural_valley_west.connect(map_mural_town, "Mural Valley - West to Mural Town")

        # Cafe Jibral
        map_cafe_jibral.connect(map_jibral_castle_town, "Cafe Jibral to Jibral Castle Town")

        # World - Western Jibral Plains
        map_world_western_jibral_plains.connect(map_world_road_to_jibral, "World - Western Jibral Plains to World - Road to Jibral")
        map_world_western_jibral_plains.connect(map_world_northern_jibral_plains, "World - Western Jibral Plains to World - Northern Jibral Plains")
        map_world_western_jibral_plains.connect(map_road_to_jibral, "World - Western Jibral Plains to Road to Jibral")
        map_world_western_jibral_plains.connect(map_world_jibral_highlands, "World - Western Jibral Plains to World - Jibral Highlands")
        map_world_western_jibral_plains.connect(map_world_jibral_mountains, "World - Western Jibral Plains to World - Jibral Mountains")
        map_world_western_jibral_plains.connect(map_world_near_jibral_castle, "World - Western Jibral Plains to World - Near Jibral Castle")
        map_world_western_jibral_plains.connect(map_world_gul_mountains, "World - Western Jibral Plains to World - Gul Mountains")

        # Sheep Tribe Camp - Wilderness
        map_sheep_tribe_camp_wilderness.connect(map_lot_wilderness_west, "Sheep Tribe Camp - Wilderness to Lot Wilderness - West")
        map_sheep_tribe_camp_wilderness.connect(map_sheep_tribe_camp_forest, "Sheep Tribe Camp - Wilderness to Sheep Tribe Camp - Forest")
        map_sheep_tribe_camp_wilderness.connect(map_lot_wilderness_east, "Sheep Tribe Camp - Wilderness to Lot Wilderness - East")

        # Feenu's House
        map_feenus_house.connect(map_kelaso_village_underground, "Feenu's House to Kelaso Village - Underground")

        # World - Northern Lal Mountains
        map_world_northern_lal_mountains.connect(map_world_noluta_village_west, "World - Northern Lal Mountains to World - Noluta Village - West")
        map_world_northern_lal_mountains.connect(map_world_near_noluta_village, "World - Northern Lal Mountains to World - Near Noluta Village")
        map_world_northern_lal_mountains.connect(map_world_sea, "World - Northern Lal Mountains to World - Sea")
        map_world_northern_lal_mountains.connect(map_world_southern_lal_mountains, "World - Northern Lal Mountains to World - Southern Lal Mountains")
        map_world_northern_lal_mountains.connect(map_world_giant_snow_fields, "World - Northern Lal Mountains to World - Giant Snow Fields")
        map_world_northern_lal_mountains.connect(map_world_mechat_dock, "World - Northern Lal Mountains to World - Mechat Dock")
        map_world_northern_lal_mountains.connect(map_world_lal_highlands, "World - Northern Lal Mountains to World - Lal Highlands")

        # Drill Machine - Cockpit
        map_drill_machine_cockpit.connect(map_drill_machine_cockpit, "Drill Machine - Cockpit to Drill Machine - Cockpit")
        map_drill_machine_cockpit.connect(map_drill_machine_1f, "Drill Machine - Cockpit to Drill Machine - 1F")
        map_drill_machine_cockpit.connect(map_drill_machine_3f, "Drill Machine - Cockpit to Drill Machine - 3F")

        # Exile Forest - Caverns
        map_exile_forest_caverns.connect(map_exile_forest_caverns, "Exile Forest - Caverns to Exile Forest - Caverns")
        map_exile_forest_caverns.connect(map_exile_forest, "Exile Forest - Caverns to Exile Forest")
        map_exile_forest_caverns.connect(map_alumaru_village, "Exile Forest - Caverns to Alumaru Village")

        # World - Near Ancient Ruins - Forest
        map_world_near_ancient_ruins_forest.connect(map_world_eastern_lot_wilderness, "World - Near Ancient Ruins - Forest to World - Eastern Lot Wilderness ")
        map_world_near_ancient_ruins_forest.connect(map_world_sea, "World - Near Ancient Ruins - Forest to World - Sea")
        map_world_near_ancient_ruins_forest.connect(map_ancient_ruins_forest, "World - Near Ancient Ruins - Forest to Ancient Ruins - Forest")
        map_world_near_ancient_ruins_forest.connect(map_world_gul_highlands, "World - Near Ancient Ruins - Forest to World - Gul Highlands")
        map_world_near_ancient_ruins_forest.connect(map_world_near_talta_village, "World - Near Ancient Ruins - Forest to World - Near Talta Village")
        map_world_near_ancient_ruins_forest.connect(map_world_gul_mountains, "World - Near Ancient Ruins - Forest to World - Gul Mountains")
        map_world_near_ancient_ruins_forest.connect(map_world_talta_mountains, "World - Near Ancient Ruins - Forest to World - Talta Mountains")

        # Jibral Castle - 3F Hallway
        map_jibral_castle_3f_hallway.connect(map_jibral_castle_2f_hallway, "Jibral Castle - 3F Hallway to Jibral Castle - 2F Hallway")
        map_jibral_castle_3f_hallway.connect(map_jibral_castle_throne_room, "Jibral Castle - 3F Hallway to Jibral Castle - Throne Room")
        map_jibral_castle_3f_hallway.connect(map_jibral_castle_rooftop, "Jibral Castle - 3F Hallway to Jibral Castle - Rooftop")
        map_jibral_castle_3f_hallway.connect(map_kings_quarters, "Jibral Castle - 3F Hallway to King's Quarters")
        map_jibral_castle_3f_hallway.connect(map_guest_quarters, "Jibral Castle - 3F Hallway to Guest Quarters")

        # Jibral Castle - Throne Room
        map_jibral_castle_throne_room.connect(map_jibral_castle_3f_hallway, "Jibral Castle - Throne Room to Jibral Castle - 3F Hallway")

        # Soldiers' Waiting Quarters
        map_soldiers_waiting_quarters.connect(map_jibral_castle_basement_hallway, "Soldiers' Waiting Quarters to Jibral Castle - Basement Hallway")

        # Village Chief's House - 1F
        map_village_chiefs_house_1f.connect(map_village_chiefs_house_basement, "Village Chief's House - 1F to Village Chief's House - Basement")
        map_village_chiefs_house_1f.connect(map_lago_village, "Village Chief's House - 1F to Lago Village")

        # Nene's Fortress - 3F Hallway
        map_nenes_fortress_3f_hallway.connect(map_nenes_fortress_3f_moon_chamber, "Nene's Fortress - 3F Hallway to Nene's Fortress - 3F Moon Chamber")

        # World - Cliff Road
        map_world_cliff_road.connect(map_world_near_exile_forest, "World - Cliff Road to World - Near Exile Forest")
        map_world_cliff_road.connect(map_world_jibral_mountains, "World - Cliff Road to World - Jibral Mountains")
        map_world_cliff_road.connect(map_world_eastern_jibral_plains, "World - Cliff Road to World - Eastern Jibral Plains")
        map_world_cliff_road.connect(map_world_sea, "World - Cliff Road to World - Sea")

        # Flying Fortress - Deck
        map_flying_fortress_deck.connect(map_flying_fortress_dock, "Flying Fortress - Deck to Flying Fortress - Dock")
        map_flying_fortress_deck.connect(map_flying_fortress_1f, "Flying Fortress - Deck to Flying Fortress - 1F")

        # Eternal Engine Lab
        map_eternal_engine_lab.connect(map_mechat_lab, "Eternal Engine Lab to Mechat Lab")
        map_eternal_engine_lab.connect(map_zolas_quarters, "Eternal Engine Lab to Zola's Quarters")

        # Lot Wilderness - West
        map_lot_wilderness_west.connect(map_sheep_tribe_camp_wilderness, "Lot Wilderness - West to Sheep Tribe Camp - Wilderness")
        map_lot_wilderness_west.connect(map_world_eastern_lot_wilderness, "Lot Wilderness - West to World - Eastern Lot Wilderness ")

        # World - Near Ancient Prison
        map_world_near_ancient_prison.connect(map_world_wire_highlands, "World - Near Ancient Prison to World - Wire Highlands")
        map_world_near_ancient_prison.connect(map_ancient_prison_moat, "World - Near Ancient Prison to Ancient Prison - Moat")
        map_world_near_ancient_prison.connect(map_world_gul_highlands, "World - Near Ancient Prison to World - Gul Highlands")
        map_world_near_ancient_prison.connect(map_world_canyon_east, "World - Near Ancient Prison to World - Canyon - East")
        map_world_near_ancient_prison.connect(map_world_gul_mountains, "World - Near Ancient Prison to World - Gul Mountains")

        # Village Chief's House - Basement
        map_village_chiefs_house_basement.connect(map_village_chiefs_house_1f, "Village Chief's House - Basement to Village Chief's House - 1F")

        # World - Road to Jibral
        map_world_road_to_jibral.connect(map_world_mural_valley, "World - Road to Jibral to World - Mural Valley")
        map_world_road_to_jibral.connect(map_world_jibral_mountains, "World - Road to Jibral to World - Jibral Mountains")
        map_world_road_to_jibral.connect(map_world_coastal_road, "World - Road to Jibral to World - Coastal Road")
        map_world_road_to_jibral.connect(map_world_western_jibral_plains, "World - Road to Jibral to World - Western Jibral Plains")
        map_world_road_to_jibral.connect(map_world_talta_mountains, "World - Road to Jibral to World - Talta Mountains")

        # Jibral Castle - 2F Hallway
        map_jibral_castle_2f_hallway.connect(map_jibral_castle_1f_great_hall, "Jibral Castle - 2F Hallway to Jibral Castle - 1F Great Hall")
        map_jibral_castle_2f_hallway.connect(map_minister_of_states_hall, "Jibral Castle - 2F Hallway to Minister of State's Hall")
        map_jibral_castle_2f_hallway.connect(map_jibral_castle_3f_hallway, "Jibral Castle - 2F Hallway to Jibral Castle - 3F Hallway")
        map_jibral_castle_2f_hallway.connect(map_blademasters_waiting_quarters, "Jibral Castle - 2F Hallway to Blademasters' Waiting Quarters")
        map_jibral_castle_2f_hallway.connect(map_senior_ministers_hall, "Jibral Castle - 2F Hallway to Senior Minister's Hall")
        map_jibral_castle_2f_hallway.connect(map_zolas_quarters, "Jibral Castle - 2F Hallway to Zola's Quarters")
        map_jibral_castle_2f_hallway.connect(map_jibral_castle_inner_courtyard, "Jibral Castle - 2F Hallway to Jibral Castle - Inner Courtyard ")

        # Flying Fortress - Warp Device Hall
        map_flying_fortress_warp_device_hall.connect(map_flying_fortress_engine_room_5, "Flying Fortress - Warp Device Hall to Flying Fortress - Engine Room 5")
        map_flying_fortress_warp_device_hall.connect(map_flying_fortress_2f, "Flying Fortress - Warp Device Hall to Flying Fortress - 2F")

        # Zola's Quarters
        map_zolas_quarters.connect(map_jibral_castle_2f_hallway, "Zola's Quarters to Jibral Castle - 2F Hallway")

        # Baroy Town - Temple Basement
        map_baroy_town_temple_basement.connect(map_baroy_town_temple, "Baroy Town - Temple Basement to Baroy Town - Temple")

        # World - Near Exile Forest
        map_world_near_exile_forest.connect(map_world_cliff_road, "World - Near Exile Forest to World - Cliff Road")
        map_world_near_exile_forest.connect(map_world_exile_forest, "World - Near Exile Forest to World - Exile Forest")
        map_world_near_exile_forest.connect(map_world_jibral_mountains, "World - Near Exile Forest to World - Jibral Mountains")
        map_world_near_exile_forest.connect(map_world_sea, "World - Near Exile Forest to World - Sea")
        map_world_near_exile_forest.connect(map_world_near_alumaru_village, "World - Near Exile Forest to World - Near Alumaru Village")

        # Treasure Storehouse
        map_treasure_storehouse.connect(map_jeelalas_manor, "Treasure Storehouse to Jeelala's Manor")
        map_treasure_storehouse.connect(map_treasure_storehouse_1b, "Treasure Storehouse to Treasure Storehouse - 1B")

        # Shady Room
        map_shady_room.connect(map_jibral_castle_town, "Shady Room to Jibral Castle Town")

        # Drill Machine - 1F
        map_drill_machine_1f.connect(map_ancient_hospital_ruins_entrance, "Drill Machine - 1F to Ancient Hospital Ruins - Entrance")
        map_drill_machine_1f.connect(map_drill_machine_2f, "Drill Machine - 1F to Drill Machine - 2F")
        map_drill_machine_1f.connect(map_drill_machine_cockpit, "Drill Machine - 1F to Drill Machine - Cockpit")
        map_drill_machine_1f.connect(map_lago_village, "Drill Machine - 1F to Lago Village")

        # Sea Cube - Hall
        map_sea_cube_hall.connect(map_sea_cube_deepest_area, "Sea Cube - Hall to Sea Cube - Deepest Area")

        # Sea Cube - Deepest Area
        map_sea_cube_deepest_area.connect(map_sea_cube_hall, "Sea Cube - Deepest Area to Sea Cube - Hall")
        map_sea_cube_deepest_area.connect(map_sea_cube_level_3, "Sea Cube - Deepest Area to Sea Cube - Level 3")

        # Mural Town
        map_mural_town.connect(map_mural_valley_east, "Mural Town to Mural Valley - East")
        map_mural_town.connect(map_mural_valley_west, "Mural Town to Mural Valley - West")

        # Primitive Cube - Level 2
        map_primitive_cube_level_2.connect(map_primitive_cube_sanctuary_chamber, "Primitive Cube - Level 2 to Primitive Cube - Sanctuary Chamber")
        map_primitive_cube_level_2.connect(map_primitive_cube_level_1, "Primitive Cube - Level 2 to Primitive Cube - Level 1")

        # Marumaro's House - 1F
        map_marumaros_house_1f.connect(map_lago_village, "Marumaro's House - 1F to Lago Village")
        map_marumaros_house_1f.connect(map_marumaros_house_basement, "Marumaro's House - 1F to Marumaro's House - Basement")

        # Mr. Bederay's House
        map_mr_bederays_house.connect(map_pachess_town, "Mr. Bederay's House to Pachess Town")

        # World - Island of the Dead
        map_world_island_of_the_dead.connect(map_forest_of_the_dead, "World - Island of the Dead to Forest of the Dead")
        map_world_island_of_the_dead.connect(map_world_sea, "World - Island of the Dead to World - Sea")
        map_world_island_of_the_dead.connect(map_world_wetlands, "World - Island of the Dead to World - Wetlands")
        map_world_island_of_the_dead.connect(map_undersea_caverns, "World - Island of the Dead to Undersea Caverns")
        map_world_island_of_the_dead.connect(map_sheep_tribe_camp_forest, "World - Island of the Dead to Sheep Tribe Camp - Forest")

        # Old Lady's House - 1F
        map_old_ladys_house_1f.connect(map_old_ladys_house_2f, "Old Lady's House - 1F to Old Lady's House - 2F")
        map_old_ladys_house_1f.connect(map_devour_village, "Old Lady's House - 1F to Devour Village")

        # Glass Spires
        map_glass_spires.connect(map_world_great_desert, "Glass Spires to World - Great Desert")

        # Town Hall
        map_town_hall.connect(map_lago_village, "Town Hall to Lago Village")
        map_town_hall.connect(map_town_hall, "Town Hall to Town Hall")

        # Ancient Factory
        map_ancient_factory.connect(map_wire_highlands, "Ancient Factory to Wire Highlands")
        map_ancient_factory.connect(map_underground_river, "Ancient Factory to Underground River")
        map_ancient_factory.connect(map_ancient_factory, "Ancient Factory to Ancient Factory")

        # World - Northern Giant Ice Fields
        map_world_northern_giant_ice_fields.connect(map_cube_worlds, "World - Northern Giant Ice Fields to Cube Worlds")
        map_world_northern_giant_ice_fields.connect(map_world_giant_ice_mountains, "World - Northern Giant Ice Fields to World - Giant Ice Mountains")
        map_world_northern_giant_ice_fields.connect(map_world_sea, "World - Northern Giant Ice Fields to World - Sea")
        map_world_northern_giant_ice_fields.connect(map_world_southern_giant_ice_fields, "World - Northern Giant Ice Fields to World - Southern Giant Ice Fields")
        map_world_northern_giant_ice_fields.connect(map_mecha_robo_cube, "World - Northern Giant Ice Fields to Mecha Robo Cube")
        map_world_northern_giant_ice_fields.connect(map_world_canyon_west, "World - Northern Giant Ice Fields to World - Canyon - West")
        map_world_northern_giant_ice_fields.connect(map_nenes_fortress_pit, "World - Northern Giant Ice Fields to Nene's Fortress - Pit")

        # Fushira's Workshop
        map_fushiras_workshop.connect(map_talta_village, "Fushira's Workshop to Talta Village")

        # Jibral Castle - Rooftop
        map_jibral_castle_rooftop.connect(map_jibral_castle_3f_hallway, "Jibral Castle - Rooftop to Jibral Castle - 3F Hallway")
        map_jibral_castle_rooftop.connect(map_flying_fortress_deck, "Jibral Castle - Rooftop to Flying Fortress - Deck")

        # Bodyguard's Office
        map_bodyguards_office.connect(map_jibral_castle_town, "Bodyguard's Office to Jibral Castle Town")

        # Flying Fortress - Dock
        map_flying_fortress_dock.connect(map_flying_fortress_dock, "Flying Fortress - Dock to Flying Fortress - Dock")
        map_flying_fortress_dock.connect(map_flying_fortress_engine_room_5, "Flying Fortress - Dock to Flying Fortress - Engine Room 5")
        map_flying_fortress_dock.connect(map_jibral_castle_1f_great_hall, "Flying Fortress - Dock to Jibral Castle - 1F Great Hall")
        map_flying_fortress_dock.connect(map_flying_fortress, "Flying Fortress - Dock to Flying Fortress")

        # Underground River
        map_underground_river.connect(map_ancient_factory, "Underground River to Ancient Factory")
        map_underground_river.connect(map_baroy_town_gate_room, "Underground River to Baroy Town - Gate Room")

        # Tent
        map_tent.connect(map_talta_village_camp, "Tent to Talta Village Camp")

        # Pacifist's House 
        map_pacifists_house.connect(map_pachess_town, "Pacifist's House  to Pachess Town")

        # Ancient Ruins - Forest
        map_ancient_ruins_forest.connect(map_world_near_ancient_ruins_forest, "Ancient Ruins - Forest to World - Near Ancient Ruins - Forest")
        map_ancient_ruins_forest.connect(map_ancient_ruins_forest, "Ancient Ruins - Forest to Ancient Ruins - Forest")

        # Lounge
        map_lounge.connect(map_jibral_castle_basement_hallway, "Lounge to Jibral Castle - Basement Hallway")

        # Kelaso Lodge
        map_kelaso_lodge.connect(map_kelaso_village, "Kelaso Lodge to Kelaso Village")
        map_kelaso_lodge.connect(map_kelaso_village_underground, "Kelaso Lodge to Kelaso Village - Underground")

        # Baroy Town - Gate Room
        map_baroy_town_gate_room.connect(map_maintenance_room, "Baroy Town - Gate Room to Maintenance Room")
        map_baroy_town_gate_room.connect(map_baroy_town, "Baroy Town - Gate Room to Baroy Town")
        map_baroy_town_gate_room.connect(map_underground_river, "Baroy Town - Gate Room to Underground River")
        map_baroy_town_gate_room.connect(map_control_room, "Baroy Town - Gate Room to Control Room")

        # Mecha Base - 3F
        map_mecha_base_3f.connect(map_mecha_base_2f, "Mecha Base - 3F to Mecha Base - 2F")
        map_mecha_base_3f.connect(map_mecha_base_4f, "Mecha Base - 3F to Mecha Base - 4F")

        # World - Northern Jibral Plains
        map_world_northern_jibral_plains.connect(map_world_jibral_highlands, "World - Northern Jibral Plains to World - Jibral Highlands")
        map_world_northern_jibral_plains.connect(map_world_sea, "World - Northern Jibral Plains to World - Sea")
        map_world_northern_jibral_plains.connect(map_world_eastern_jibral_plains, "World - Northern Jibral Plains to World - Eastern Jibral Plains")
        map_world_northern_jibral_plains.connect(map_world_near_jibral_castle, "World - Northern Jibral Plains to World - Near Jibral Castle")
        map_world_northern_jibral_plains.connect(map_jibral_castle_town_castle_gate, "World - Northern Jibral Plains to Jibral Castle Town - Castle Gate")
        map_world_northern_jibral_plains.connect(map_world_western_jibral_plains, "World - Northern Jibral Plains to World - Western Jibral Plains")

        # World - Exile Forest
        map_world_exile_forest.connect(map_exile_forest, "World - Exile Forest to Exile Forest")
        map_world_exile_forest.connect(map_world_jibral_mountains, "World - Exile Forest to World - Jibral Mountains")
        map_world_exile_forest.connect(map_world_near_exile_forest, "World - Exile Forest to World - Near Exile Forest")
        map_world_exile_forest.connect(map_world_sea, "World - Exile Forest to World - Sea")
        map_world_exile_forest.connect(map_world_exile_forest_north, "World - Exile Forest to World - Exile Forest - North")

        # World - Exile Forest - North
        map_world_exile_forest_north.connect(map_world_sea, "World - Exile Forest - North to World - Sea")
        map_world_exile_forest_north.connect(map_world_exile_forest, "World - Exile Forest - North to World - Exile Forest")

        # Undersea Caverns
        map_undersea_caverns.connect(map_world_wetlands, "Undersea Caverns to World - Wetlands")
        map_undersea_caverns.connect(map_world_island_of_the_dead, "Undersea Caverns to World - Island of the Dead")

        # Nene's Fortress - 3F Moon Chamber
        map_nenes_fortress_3f_moon_chamber.connect(map_nenes_fortress_4f_hallway, "Nene's Fortress - 3F Moon Chamber to Nene's Fortress - 4F Hallway")
        map_nenes_fortress_3f_moon_chamber.connect(map_nenes_fortress_3f_hallway, "Nene's Fortress - 3F Moon Chamber to Nene's Fortress - 3F Hallway")

        # Nene's Fortress - 5F Servant Chamber
        map_nenes_fortress_5f_servant_chamber.connect(map_nenes_fortress_5f_hallway, "Nene's Fortress - 5F Servant Chamber to Nene's Fortress - 5F Hallway")
        map_nenes_fortress_5f_servant_chamber.connect(map_nenes_fortress_top_floor, "Nene's Fortress - 5F Servant Chamber to Nene's Fortress - Top Floor")

        # Jiro's House - 1F
        map_jiros_house_1f.connect(map_jiros_house_2f, "Jiro's House - 1F to Jiro's House - 2F")
        map_jiros_house_1f.connect(map_talta_village, "Jiro's House - 1F to Talta Village")

        # Downloadable Content Map
        map_downloadable_content_map.connect(map_cube_worlds, "Downloadable Content Map to Cube Worlds")

        # Flying Fortress - 2F
        map_flying_fortress_2f.connect(map_flying_fortress_center_shaft, "Flying Fortress - 2F to Flying Fortress - Center Shaft")
        map_flying_fortress_2f.connect(map_flying_fortress_warp_device_hall, "Flying Fortress - 2F to Flying Fortress - Warp Device Hall")
        map_flying_fortress_2f.connect(map_flying_fortress_1f, "Flying Fortress - 2F to Flying Fortress - 1F")
        map_flying_fortress_2f.connect(map_flying_fortress, "Flying Fortress - 2F to Flying Fortress")

        # Jiro's House - 2F
        map_jiros_house_2f.connect(map_jiros_house_1f, "Jiro's House - 2F to Jiro's House - 1F")

        # Control Room
        map_control_room.connect(map_baroy_town_gate_room, "Control Room to Baroy Town - Gate Room")

        # Talta Village
        map_talta_village.connect(map_ancient_ruins_caverns, "Talta Village to Ancient Ruins - Caverns")
        map_talta_village.connect(map_shus_house, "Talta Village to Shu's House")
        map_talta_village.connect(map_klukes_house_1f, "Talta Village to Kluke's House - 1F")
        map_talta_village.connect(map_private_house, "Talta Village to Private House")
        map_talta_village.connect(map_world_near_talta_village, "Talta Village to World - Near Talta Village")
        map_talta_village.connect(map_jiros_house_1f, "Talta Village to Jiro's House - 1F")
        map_talta_village.connect(map_item_shop, "Talta Village to Item Shop")
        map_talta_village.connect(map_fushiras_workshop, "Talta Village to Fushira's Workshop")
        map_talta_village.connect(map_talta_village, "Talta Village to Talta Village")
        map_talta_village.connect(map_inn, "Talta Village to Inn")

        # Item and Accessory Shop
        map_item_and_accessory_shop.connect(map_devour_village, "Item and Accessory Shop to Devour Village")

        # Drill Machine - 2F
        map_drill_machine_2f.connect(map_drill_machine_1f, "Drill Machine - 2F to Drill Machine - 1F")
        map_drill_machine_2f.connect(map_drill_machine_3f, "Drill Machine - 2F to Drill Machine - 3F")

        # Big Family's House
        map_big_familys_house.connect(map_pachess_town, "Big Family's House to Pachess Town")

        # World - Devour Forest
        map_world_devour_forest.connect(map_devour_forest, "World - Devour Forest to Devour Forest")
        map_world_devour_forest.connect(map_world_sea, "World - Devour Forest to World - Sea")
        map_world_devour_forest.connect(map_world_giant_snow_fields, "World - Devour Forest to World - Giant Snow Fields")
        map_world_devour_forest.connect(map_world_near_devour_village, "World - Devour Forest to World - Near Devour Village")

        # World - Southern Giant Ice Fields
        map_world_southern_giant_ice_fields.connect(map_world_canyon_west, "World - Southern Giant Ice Fields to World - Canyon - West")
        map_world_southern_giant_ice_fields.connect(map_world_northern_giant_ice_fields, "World - Southern Giant Ice Fields to World - Northern Giant Ice Fields")
        map_world_southern_giant_ice_fields.connect(map_world_sea, "World - Southern Giant Ice Fields to World - Sea")
        map_world_southern_giant_ice_fields.connect(map_world_gul_highlands, "World - Southern Giant Ice Fields to World - Gul Highlands")

        # Small House
        map_small_house.connect(map_village_cube, "Small House to Village Cube")

        # World - Great Desert
        map_world_great_desert.connect(map_glass_spires, "World - Great Desert to Glass Spires")
        map_world_great_desert.connect(map_world_sea, "World - Great Desert to World - Sea")
        map_world_great_desert.connect(map_world_southern_lal_mountains, "World - Great Desert to World - Southern Lal Mountains")

        # World - Sea
        map_world_sea.connect(map_world_cliff_road, "World - Sea to World - Cliff Road")
        map_world_sea.connect(map_sea_cube_level_1, "World - Sea to Sea Cube - Level 1")
        map_world_sea.connect(map_world_heavy_snow_mountains, "World - Sea to World - Heavy Snow Mountains")
        map_world_sea.connect(map_world_exile_forest, "World - Sea to World - Exile Forest")
        map_world_sea.connect(map_world_near_ancient_ruins_forest, "World - Sea to World - Near Ancient Ruins - Forest")
        map_world_sea.connect(map_world_coastal_road, "World - Sea to World - Coastal Road")
        map_world_sea.connect(map_world_southern_lal_mountains, "World - Sea to World - Southern Lal Mountains")
        map_world_sea.connect(map_world_wetlands, "World - Sea to World - Wetlands")
        map_world_sea.connect(map_world_near_alumaru_village, "World - Sea to World - Near Alumaru Village")
        map_world_sea.connect(map_world_talta_mountains, "World - Sea to World - Talta Mountains")
        map_world_sea.connect(map_world_giant_ice_mountains, "World - Sea to World - Giant Ice Mountains")
        map_world_sea.connect(map_mecha_base_1f, "World - Sea to Mecha Base - 1F")
        map_world_sea.connect(map_world_jibral_highlands, "World - Sea to World - Jibral Highlands")
        map_world_sea.connect(map_world_devour_forest, "World - Sea to World - Devour Forest")
        map_world_sea.connect(map_world_eastern_lot_wilderness, "World - Sea to World - Eastern Lot Wilderness ")
        map_world_sea.connect(map_world_jibral_mountains, "World - Sea to World - Jibral Mountains")
        map_world_sea.connect(map_world_eastern_jibral_plains, "World - Sea to World - Eastern Jibral Plains")
        map_world_sea.connect(map_world_giant_snow_fields, "World - Sea to World - Giant Snow Fields")
        map_world_sea.connect(map_world_near_exile_forest, "World - Sea to World - Near Exile Forest")
        map_world_sea.connect(map_world_island_of_the_dead, "World - Sea to World - Island of the Dead")
        map_world_sea.connect(map_world_near_lago_village, "World - Sea to World - Near Lago Village")
        map_world_sea.connect(map_world_near_kelaso_village, "World - Sea to World - Near Kelaso Village")
        map_world_sea.connect(map_world_lago_village_south, "World - Sea to World - Lago Village - South")
        map_world_sea.connect(map_world_northern_jibral_plains, "World - Sea to World - Northern Jibral Plains")
        map_world_sea.connect(map_world_pachess_plateau, "World - Sea to World - Pachess Plateau ")
        map_world_sea.connect(map_world_northern_giant_ice_fields, "World - Sea to World - Northern Giant Ice Fields")
        map_world_sea.connect(map_world_southern_deserted_island, "World - Sea to World - Southern Deserted Island")
        map_world_sea.connect(map_world_southwestern_deserted_island, "World - Sea to World - Southwestern Deserted Island")
        map_world_sea.connect(map_world_laser_field, "World - Sea to World - Laser Field")
        map_world_sea.connect(map_world_exile_forest_north, "World - Sea to World - Exile Forest - North")
        map_world_sea.connect(map_world_near_devour_village, "World - Sea to World - Near Devour Village")
        map_world_sea.connect(map_world_noluta_village_west, "World - Sea to World - Noluta Village - West")
        map_world_sea.connect(map_world_western_deserted_island, "World - Sea to World - Western Deserted Island")
        map_world_sea.connect(map_world_western_lot_wilderness, "World - Sea to World - Western Lot Wilderness ")
        map_world_sea.connect(map_world_northern_lal_mountains, "World - Sea to World - Northern Lal Mountains")
        map_world_sea.connect(map_world_southern_giant_ice_fields, "World - Sea to World - Southern Giant Ice Fields")
        map_world_sea.connect(map_world_gul_highlands, "World - Sea to World - Gul Highlands")
        map_world_sea.connect(map_world_near_mechat_crash_site, "World - Sea to World - Near Mechat Crash Site")
        map_world_sea.connect(map_upper_mecha_base_1f, "World - Sea to Upper Mecha Base - 1F")
        map_world_sea.connect(map_world_eastern_deserted_island, "World - Sea to World - Eastern Deserted Island")
        map_world_sea.connect(map_world_great_desert, "World - Sea to World - Great Desert")

        # Noluta Village
        map_noluta_village.connect(map_spell_and_accessory_shop, "Noluta Village to Spell and Accessory Shop")
        map_noluta_village.connect(map_old_mans_house, "Noluta Village to Old Man's House")
        map_noluta_village.connect(map_inn, "Noluta Village to Inn")
        map_noluta_village.connect(map_world_near_noluta_village, "Noluta Village to World - Near Noluta Village")
        map_noluta_village.connect(map_item_shop, "Noluta Village to Item Shop")
        map_noluta_village.connect(map_noluta_village, "Noluta Village to Noluta Village")
        map_noluta_village.connect(map_frados_house, "Noluta Village to Frado's House")

        # World - Eastern Lot Wilderness 
        map_world_eastern_lot_wilderness.connect(map_world_lago_village_south, "World - Eastern Lot Wilderness  to World - Lago Village - South")
        map_world_eastern_lot_wilderness.connect(map_world_sea, "World - Eastern Lot Wilderness  to World - Sea")
        map_world_eastern_lot_wilderness.connect(map_world_near_ancient_ruins_forest, "World - Eastern Lot Wilderness  to World - Near Ancient Ruins - Forest")
        map_world_eastern_lot_wilderness.connect(map_world_western_lot_wilderness, "World - Eastern Lot Wilderness  to World - Western Lot Wilderness ")
        map_world_eastern_lot_wilderness.connect(map_world_gul_highlands, "World - Eastern Lot Wilderness  to World - Gul Highlands")
        map_world_eastern_lot_wilderness.connect(map_lot_wilderness_west, "World - Eastern Lot Wilderness  to Lot Wilderness - West")
        map_world_eastern_lot_wilderness.connect(map_world_near_mechat_crash_site, "World - Eastern Lot Wilderness  to World - Near Mechat Crash Site")

        # Pachess Town - Underground
        map_pachess_town_underground.connect(map_lasercontrol_facility, "Pachess Town - Underground to Laser-Control Facility")
        map_pachess_town_underground.connect(map_pachess_town_underground, "Pachess Town - Underground to Pachess Town - Underground")
        map_pachess_town_underground.connect(map_world_pachess_plateau, "Pachess Town - Underground to World - Pachess Plateau ")

        # Kelaso Village - Underground
        map_kelaso_village_underground.connect(map_inn, "Kelaso Village - Underground to Inn")
        map_kelaso_village_underground.connect(map_kelaso_lodge, "Kelaso Village - Underground to Kelaso Lodge")
        map_kelaso_village_underground.connect(map_general_store, "Kelaso Village - Underground to General Store")
        map_kelaso_village_underground.connect(map_feenus_house, "Kelaso Village - Underground to Feenu's House")

        # Old Lady's House - 2F
        map_old_ladys_house_2f.connect(map_old_ladys_house_1f, "Old Lady's House - 2F to Old Lady's House - 1F")

        # Nene's Fortress - 1F Hallway
        map_nenes_fortress_1f_hallway.connect(map_nenes_fortress_1f_sand_chamber, "Nene's Fortress - 1F Hallway to Nene's Fortress - 1F Sand Chamber")

        # Sea Cube - Level 2
        map_sea_cube_level_2.connect(map_sea_cube_level_1, "Sea Cube - Level 2 to Sea Cube - Level 1")
        map_sea_cube_level_2.connect(map_sea_cube_level_3, "Sea Cube - Level 2 to Sea Cube - Level 3")

        # Primitive Cube
        map_primitive_cube.connect(map_cube_worlds, "Primitive Cube to Cube Worlds")
        map_primitive_cube.connect(map_primitive_cube_level_1, "Primitive Cube to Primitive Cube - Level 1")

        # Treasure Storehouse - 1B
        map_treasure_storehouse_1b.connect(map_treasure_storehouse_2b, "Treasure Storehouse - 1B to Treasure Storehouse - 2B")
        map_treasure_storehouse_1b.connect(map_alumaru_village, "Treasure Storehouse - 1B to Alumaru Village")
        map_treasure_storehouse_1b.connect(map_treasure_storehouse, "Treasure Storehouse - 1B to Treasure Storehouse")

        # Village Cube
        map_village_cube.connect(map_small_house, "Village Cube to Small House")

        # World - Southern Lal Mountains
        map_world_southern_lal_mountains.connect(map_world_sea, "World - Southern Lal Mountains to World - Sea")
        map_world_southern_lal_mountains.connect(map_world_northern_lal_mountains, "World - Southern Lal Mountains to World - Northern Lal Mountains")
        map_world_southern_lal_mountains.connect(map_world_mechat_dock, "World - Southern Lal Mountains to World - Mechat Dock")
        map_world_southern_lal_mountains.connect(map_world_lal_highlands, "World - Southern Lal Mountains to World - Lal Highlands")
        map_world_southern_lal_mountains.connect(map_world_great_desert, "World - Southern Lal Mountains to World - Great Desert")

        # World - Near Alumaru Village
        map_world_near_alumaru_village.connect(map_alumaru_village, "World - Near Alumaru Village to Alumaru Village")
        map_world_near_alumaru_village.connect(map_world_jibral_mountains, "World - Near Alumaru Village to World - Jibral Mountains")
        map_world_near_alumaru_village.connect(map_world_sea, "World - Near Alumaru Village to World - Sea")
        map_world_near_alumaru_village.connect(map_world_near_exile_forest, "World - Near Alumaru Village to World - Near Exile Forest")

        # World - Giant Snow Fields
        map_world_giant_snow_fields.connect(map_world_heavy_snow_mountains, "World - Giant Snow Fields to World - Heavy Snow Mountains")
        map_world_giant_snow_fields.connect(map_world_devour_forest, "World - Giant Snow Fields to World - Devour Forest")
        map_world_giant_snow_fields.connect(map_world_near_noluta_village, "World - Giant Snow Fields to World - Near Noluta Village")
        map_world_giant_snow_fields.connect(map_world_sea, "World - Giant Snow Fields to World - Sea")
        map_world_giant_snow_fields.connect(map_world_northern_lal_mountains, "World - Giant Snow Fields to World - Northern Lal Mountains")

        # Devour Forest
        map_devour_forest.connect(map_world_devour_forest, "Devour Forest to World - Devour Forest")

        # Inn
        map_inn.connect(map_pachess_town, "Inn to Pachess Town")
        map_inn.connect(map_devour_village, "Inn to Devour Village")
        map_inn.connect(map_inn, "Inn to Inn")
        map_inn.connect(map_noluta_village, "Inn to Noluta Village")
        map_inn.connect(map_kelaso_village_underground, "Inn to Kelaso Village - Underground")
        map_inn.connect(map_talta_village, "Inn to Talta Village")

        # World - Near Kelaso Village
        map_world_near_kelaso_village.connect(map_kelaso_village, "World - Near Kelaso Village to Kelaso Village")
        map_world_near_kelaso_village.connect(map_world_noluta_village_west, "World - Near Kelaso Village to World - Noluta Village - West")
        map_world_near_kelaso_village.connect(map_world_sea, "World - Near Kelaso Village to World - Sea")
        map_world_near_kelaso_village.connect(map_world_giant_ice_mountains, "World - Near Kelaso Village to World - Giant Ice Mountains")

        # Maintenance Room
        map_maintenance_room.connect(map_baroy_town_gate_room, "Maintenance Room to Baroy Town - Gate Room")

        # World - Wire Highlands
        map_world_wire_highlands.connect(map_world_pachess_plateau, "World - Wire Highlands to World - Pachess Plateau ")
        map_world_wire_highlands.connect(map_world_jibral_highlands, "World - Wire Highlands to World - Jibral Highlands")
        map_world_wire_highlands.connect(map_world_near_ancient_prison, "World - Wire Highlands to World - Near Ancient Prison")
        map_world_wire_highlands.connect(map_world_canyon_east, "World - Wire Highlands to World - Canyon - East")
        map_world_wire_highlands.connect(map_wire_highlands, "World - Wire Highlands to Wire Highlands")
        map_world_wire_highlands.connect(map_ancient_prison_moat, "World - Wire Highlands to Ancient Prison - Moat")
        map_world_wire_highlands.connect(map_world_gul_mountains, "World - Wire Highlands to World - Gul Mountains")
        map_world_wire_highlands.connect(map_world_laser_field, "World - Wire Highlands to World - Laser Field")

        # Upper Mecha Base - 2F
        map_upper_mecha_base_2f.connect(map_upper_mecha_base_3f, "Upper Mecha Base - 2F to Upper Mecha Base - 3F")
        map_upper_mecha_base_2f.connect(map_upper_mecha_base_1f, "Upper Mecha Base - 2F to Upper Mecha Base - 1F")

        # World - Heavy Snow Mountains
        map_world_heavy_snow_mountains.connect(map_world_noluta_village_west, "World - Heavy Snow Mountains to World - Noluta Village - West")
        map_world_heavy_snow_mountains.connect(map_world_giant_ice_mountains, "World - Heavy Snow Mountains to World - Giant Ice Mountains")
        map_world_heavy_snow_mountains.connect(map_world_near_noluta_village, "World - Heavy Snow Mountains to World - Near Noluta Village")
        map_world_heavy_snow_mountains.connect(map_world_sea, "World - Heavy Snow Mountains to World - Sea")
        map_world_heavy_snow_mountains.connect(map_world_giant_snow_fields, "World - Heavy Snow Mountains to World - Giant Snow Fields")

        # Ancient Hospital Ruins - Entrance
        map_ancient_hospital_ruins_entrance.connect(map_drill_machine_1f, "Ancient Hospital Ruins - Entrance to Drill Machine - 1F")
        map_ancient_hospital_ruins_entrance.connect(map_ancient_hospital_ruins_1f, "Ancient Hospital Ruins - Entrance to Ancient Hospital Ruins - 1F")

        # Flying Fortress - Center Shaft
        map_flying_fortress_center_shaft.connect(map_flying_fortress_2f, "Flying Fortress - Center Shaft to Flying Fortress - 2F")

        # Exile Forest
        map_exile_forest.connect(map_world_exile_forest, "Exile Forest to World - Exile Forest")
        map_exile_forest.connect(map_exile_forest_caverns, "Exile Forest to Exile Forest - Caverns")

        # Frado's House
        map_frados_house.connect(map_noluta_village, "Frado's House to Noluta Village")

        # Accessory Shop
        map_accessory_shop.connect(map_lago_village, "Accessory Shop to Lago Village")
        map_accessory_shop.connect(map_pachess_town, "Accessory Shop to Pachess Town")
        map_accessory_shop.connect(map_item_shop, "Accessory Shop to Item Shop")

        # World - Wetlands
        map_world_wetlands.connect(map_world_lago_village_south, "World - Wetlands to World - Lago Village - South")
        map_world_wetlands.connect(map_undersea_caverns, "World - Wetlands to Undersea Caverns")
        map_world_wetlands.connect(map_world_western_deserted_island, "World - Wetlands to World - Western Deserted Island")
        map_world_wetlands.connect(map_world_sea, "World - Wetlands to World - Sea")
        map_world_wetlands.connect(map_world_island_of_the_dead, "World - Wetlands to World - Island of the Dead")

        # Private House - Village Outskirts
        map_private_house_village_outskirts.connect(map_devour_village, "Private House - Village Outskirts to Devour Village")

        # Mecha Base - 1F
        map_mecha_base_1f.connect(map_mecha_base_2f, "Mecha Base - 1F to Mecha Base - 2F")
        map_mecha_base_1f.connect(map_world_southern_giant_ice_fields, "Mecha Base - 1F to World - Southern Giant Ice Fields")

        # World - Near Devour Village
        map_world_near_devour_village.connect(map_devour_village, "World - Near Devour Village to Devour Village")
        map_world_near_devour_village.connect(map_world_sea, "World - Near Devour Village to World - Sea")
        map_world_near_devour_village.connect(map_world_devour_forest, "World - Near Devour Village to World - Devour Forest")

        # Nene's Fortress - 4F Hallway
        map_nenes_fortress_4f_hallway.connect(map_nenes_fortress_4f_machine_chamber, "Nene's Fortress - 4F Hallway to Nene's Fortress - 4F Machine Chamber")

        # House by General Store
        map_house_by_general_store.connect(map_baroy_town, "House by General Store to Baroy Town")

        # Inn - 1F
        map_inn_1f.connect(map_jibral_castle_town, "Inn - 1F to Jibral Castle Town")
        map_inn_1f.connect(map_inn_2f, "Inn - 1F to Inn - 2F")
        map_inn_1f.connect(map_alumaru_village, "Inn - 1F to Alumaru Village")
        map_inn_1f.connect(map_baroy_town, "Inn - 1F to Baroy Town")

        # Marumaro's House - Basement
        map_marumaros_house_basement.connect(map_marumaros_house_1f, "Marumaro's House - Basement to Marumaro's House - 1F")

        # Private House
        map_private_house.connect(map_talta_village, "Private House to Talta Village")
        map_private_house.connect(map_devour_village, "Private House to Devour Village")

        # World - Coastal Road
        map_world_coastal_road.connect(map_world_road_to_jibral, "World - Coastal Road to World - Road to Jibral")
        map_world_coastal_road.connect(map_world_sea, "World - Coastal Road to World - Sea")
        map_world_coastal_road.connect(map_world_jibral_mountains, "World - Coastal Road to World - Jibral Mountains")
        map_world_coastal_road.connect(map_world_near_talta_village, "World - Coastal Road to World - Near Talta Village")
        map_world_coastal_road.connect(map_road_to_jibral, "World - Coastal Road to Road to Jibral")
        map_world_coastal_road.connect(map_world_talta_mountains, "World - Coastal Road to World - Talta Mountains")

        # Jibral Castle - Inner Courtyard 
        map_jibral_castle_inner_courtyard.connect(map_jibral_castle_2f_hallway, "Jibral Castle - Inner Courtyard  to Jibral Castle - 2F Hallway")
        map_jibral_castle_inner_courtyard.connect(map_jibral_castle_town, "Jibral Castle - Inner Courtyard  to Jibral Castle Town")

        # Mecha Robo Cube
        map_mecha_robo_cube.connect(map_world_northern_giant_ice_fields, "Mecha Robo Cube to World - Northern Giant Ice Fields")
        map_mecha_robo_cube.connect(map_cube_worlds, "Mecha Robo Cube to Cube Worlds")

        # Gul Mountains
        map_gul_mountains.connect(map_world_gul_mountains, "Gul Mountains to World - Gul Mountains")

        # Mural Valley - East
        map_mural_valley_east.connect(map_road_to_jibral, "Mural Valley - East to Road to Jibral")
        map_mural_valley_east.connect(map_mural_town, "Mural Valley - East to Mural Town")

        # World - Lago Village - South
        map_world_lago_village_south.connect(map_world_eastern_lot_wilderness, "World - Lago Village - South to World - Eastern Lot Wilderness ")
        map_world_lago_village_south.connect(map_world_sea, "World - Lago Village - South to World - Sea")
        map_world_lago_village_south.connect(map_world_western_lot_wilderness, "World - Lago Village - South to World - Western Lot Wilderness ")
        map_world_lago_village_south.connect(map_world_wetlands, "World - Lago Village - South to World - Wetlands")
        map_world_lago_village_south.connect(map_world_near_mechat_crash_site, "World - Lago Village - South to World - Near Mechat Crash Site")
        map_world_lago_village_south.connect(map_world_near_lago_village, "World - Lago Village - South to World - Near Lago Village")

        # Treasure Storehouse - 2B
        map_treasure_storehouse_2b.connect(map_treasure_storehouse_1b, "Treasure Storehouse - 2B to Treasure Storehouse - 1B")

        # Sea Cube - Level 1
        map_sea_cube_level_1.connect(map_sea_cube_level_2, "Sea Cube - Level 1 to Sea Cube - Level 2")
        map_sea_cube_level_1.connect(map_world_sea, "Sea Cube - Level 1 to World - Sea")

        # World - Eastern Deserted Island
        map_world_eastern_deserted_island.connect(map_world_sea, "World - Eastern Deserted Island to World - Sea")

        # Ancient Hospital Ruins - Hall
        map_ancient_hospital_ruins_hall.connect(map_ancient_hospital_ruins_3f, "Ancient Hospital Ruins - Hall to Ancient Hospital Ruins - 3F")
        map_ancient_hospital_ruins_hall.connect(map_ancient_hospital_ruins_urn_room, "Ancient Hospital Ruins - Hall to Ancient Hospital Ruins - Urn Room")

        # Upper Mecha Base - 1F
        map_upper_mecha_base_1f.connect(map_world_sea, "Upper Mecha Base - 1F to World - Sea")
        map_upper_mecha_base_1f.connect(map_upper_mecha_base_2f, "Upper Mecha Base - 1F to Upper Mecha Base - 2F")

        # Upper Mecha Base - 4F
        map_upper_mecha_base_4f.connect(map_upper_mecha_base_top_floor, "Upper Mecha Base - 4F to Upper Mecha Base - Top Floor")
        map_upper_mecha_base_4f.connect(map_upper_mecha_base_3f, "Upper Mecha Base - 4F to Upper Mecha Base - 3F")

        # Nene's Fortress - 1F Sand Chamber
        map_nenes_fortress_1f_sand_chamber.connect(map_nenes_fortress_2f_hallway, "Nene's Fortress - 1F Sand Chamber to Nene's Fortress - 2F Hallway")
        map_nenes_fortress_1f_sand_chamber.connect(map_nenes_fortress_1f_hallway, "Nene's Fortress - 1F Sand Chamber to Nene's Fortress - 1F Hallway")

        # World - Jibral Highlands
        map_world_jibral_highlands.connect(map_world_northern_jibral_plains, "World - Jibral Highlands to World - Northern Jibral Plains")
        map_world_jibral_highlands.connect(map_laser_field, "World - Jibral Highlands to Laser Field")
        map_world_jibral_highlands.connect(map_world_wire_highlands, "World - Jibral Highlands to World - Wire Highlands")
        map_world_jibral_highlands.connect(map_world_sea, "World - Jibral Highlands to World - Sea")
        map_world_jibral_highlands.connect(map_world_western_jibral_plains, "World - Jibral Highlands to World - Western Jibral Plains")
        map_world_jibral_highlands.connect(map_world_gul_mountains, "World - Jibral Highlands to World - Gul Mountains")
        map_world_jibral_highlands.connect(map_world_laser_field, "World - Jibral Highlands to World - Laser Field")

        # Head Doctor's Room
        map_head_doctors_room.connect(map_ancient_hospital_ruins_2f, "Head Doctor's Room to Ancient Hospital Ruins - 2F")

        # Mecha Base - 4F
        map_mecha_base_4f.connect(map_mecha_base_top_floor, "Mecha Base - 4F to Mecha Base - Top Floor")
        map_mecha_base_4f.connect(map_mecha_base_3f, "Mecha Base - 4F to Mecha Base - 3F")

        # Primitive Cube - Sanctuary Chamber
        map_primitive_cube_sanctuary_chamber.connect(map_primitive_cube_level_2, "Primitive Cube - Sanctuary Chamber to Primitive Cube - Level 2")
        map_primitive_cube_sanctuary_chamber.connect(map_primitive_cube_cauldron_chamber, "Primitive Cube - Sanctuary Chamber to Primitive Cube - Cauldron Chamber")

        # Ancient Hospital Ruins - Urn Room
        map_ancient_hospital_ruins_urn_room.connect(map_ancient_hospital_ruins_hall, "Ancient Hospital Ruins - Urn Room to Ancient Hospital Ruins - Hall")
        map_ancient_hospital_ruins_urn_room.connect(map_drill_machine_cockpit, "Ancient Hospital Ruins - Urn Room to Drill Machine - Cockpit")

        # Kluke's House - 2F
        map_klukes_house_2f.connect(map_klukes_house_1f, "Kluke's House - 2F to Kluke's House - 1F")

        # World - Near Talta Village
        map_world_near_talta_village.connect(map_world_mural_valley, "World - Near Talta Village to World - Mural Valley")
        map_world_near_talta_village.connect(map_talta_village, "World - Near Talta Village to Talta Village")
        map_world_near_talta_village.connect(map_world_gul_mountains, "World - Near Talta Village to World - Gul Mountains")
        map_world_near_talta_village.connect(map_world_near_ancient_ruins_forest, "World - Near Talta Village to World - Near Ancient Ruins - Forest")
        map_world_near_talta_village.connect(map_world_coastal_road, "World - Near Talta Village to World - Coastal Road")
        map_world_near_talta_village.connect(map_world_jibral_mountains, "World - Near Talta Village to World - Jibral Mountains")
        map_world_near_talta_village.connect(map_ancient_ruins_caverns, "World - Near Talta Village to Ancient Ruins - Caverns")
        map_world_near_talta_village.connect(map_world_talta_mountains, "World - Near Talta Village to World - Talta Mountains")

        # Nene's Fortress - Pit
        map_nenes_fortress_pit.connect(map_nenes_fortress_1f_hallway, "Nene's Fortress - Pit to Nene's Fortress - 1F Hallway")
        map_nenes_fortress_pit.connect(map_world_northern_giant_ice_fields, "Nene's Fortress - Pit to World - Northern Giant Ice Fields")

        # House Near Temple
        map_house_near_temple.connect(map_baroy_town, "House Near Temple to Baroy Town")

        # Large Family's House
        map_large_familys_house.connect(map_pachess_town, "Large Family's House to Pachess Town")

        # Mechat Crash Site
        map_mechat_crash_site.connect(map_world_near_mechat_crash_site, "Mechat Crash Site to World - Near Mechat Crash Site")

        # Upper Mecha Base - 3F
        map_upper_mecha_base_3f.connect(map_upper_mecha_base_2f, "Upper Mecha Base - 3F to Upper Mecha Base - 2F")
        map_upper_mecha_base_3f.connect(map_upper_mecha_base_4f, "Upper Mecha Base - 3F to Upper Mecha Base - 4F")

        # Primitive Cube - Level 1
        map_primitive_cube_level_1.connect(map_primitive_cube_level_2, "Primitive Cube - Level 1 to Primitive Cube - Level 2")
        map_primitive_cube_level_1.connect(map_primitive_cube_cauldron_chamber, "Primitive Cube - Level 1 to Primitive Cube - Cauldron Chamber")
        map_primitive_cube_level_1.connect(map_primitive_cube, "Primitive Cube - Level 1 to Primitive Cube")

        # King's Quarters
        map_kings_quarters.connect(map_jibral_castle_3f_hallway, "King's Quarters to Jibral Castle - 3F Hallway")

        # World - Laser Field
        map_world_laser_field.connect(map_world_wire_highlands, "World - Laser Field to World - Wire Highlands")
        map_world_laser_field.connect(map_world_jibral_highlands, "World - Laser Field to World - Jibral Highlands")
        map_world_laser_field.connect(map_world_sea, "World - Laser Field to World - Sea")
        map_world_laser_field.connect(map_world_pachess_plateau, "World - Laser Field to World - Pachess Plateau ")

        # Mechat Lab
        map_mechat_lab.connect(map_jibral_castle_basement_hallway, "Mechat Lab to Jibral Castle - Basement Hallway")
        map_mechat_lab.connect(map_eternal_engine_lab, "Mechat Lab to Eternal Engine Lab")

        # Laser Field
        map_laser_field.connect(map_baroy_town, "Laser Field to Baroy Town")
        map_laser_field.connect(map_world_jibral_highlands, "Laser Field to World - Jibral Highlands")

        # Ancient Prison - Moat
        map_ancient_prison_moat.connect(map_world_wire_highlands, "Ancient Prison - Moat to World - Wire Highlands")
        map_ancient_prison_moat.connect(map_world_near_ancient_prison, "Ancient Prison - Moat to World - Near Ancient Prison")
        map_ancient_prison_moat.connect(map_giant_snow_fields, "Ancient Prison - Moat to Giant Snow Fields")

        # Aurora Ruins
        map_aurora_ruins.connect(map_world_near_aurora_ruins, "Aurora Ruins to World - Near Aurora Ruins")

        # Shop
        map_shop.connect(map_alumaru_village, "Shop to Alumaru Village")

        # Ancient Hospital Ruins - 1F
        map_ancient_hospital_ruins_1f.connect(map_ancient_hospital_ruins_2f, "Ancient Hospital Ruins - 1F to Ancient Hospital Ruins - 2F")
        map_ancient_hospital_ruins_1f.connect(map_ancient_hospital_ruins_entrance, "Ancient Hospital Ruins - 1F to Ancient Hospital Ruins - Entrance")
        map_ancient_hospital_ruins_1f.connect(map_ancient_hospital_ruins_3f, "Ancient Hospital Ruins - 1F to Ancient Hospital Ruins - 3F")

        # Castle Cube
        map_castle_cube.connect(map_village_cube, "Castle Cube to Village Cube")

        # World - Canyon - East
        map_world_canyon_east.connect(map_world_near_pachess_town, "World - Canyon - East to World - Near Pachess Town")
        map_world_canyon_east.connect(map_world_pachess_plateau, "World - Canyon - East to World - Pachess Plateau ")
        map_world_canyon_east.connect(map_world_wire_highlands, "World - Canyon - East to World - Wire Highlands")
        map_world_canyon_east.connect(map_world_near_ancient_prison, "World - Canyon - East to World - Near Ancient Prison")
        map_world_canyon_east.connect(map_world_near_slender_rock, "World - Canyon - East to World - Near Slender Rock")
        map_world_canyon_east.connect(map_world_gul_highlands, "World - Canyon - East to World - Gul Highlands")
        map_world_canyon_east.connect(map_world_canyon_west, "World - Canyon - East to World - Canyon - West")

        # Mecha Base - Top Floor
        map_mecha_base_top_floor.connect(map_mecha_base_4f, "Mecha Base - Top Floor to Mecha Base - 4F")

        # Giant Snow Fields
        map_giant_snow_fields.connect(map_world_canyon_east, "Giant Snow Fields to World - Canyon - East")

        # Ancient Ruins - Caverns
        map_ancient_ruins_caverns.connect(map_flying_fortress, "Ancient Ruins - Caverns to Flying Fortress")
        map_ancient_ruins_caverns.connect(map_world_near_talta_village, "Ancient Ruins - Caverns to World - Near Talta Village")

        # Jibral Castle Town - Castle Gate
        map_jibral_castle_town_castle_gate.connect(map_world_northern_jibral_plains, "Jibral Castle Town - Castle Gate to World - Northern Jibral Plains")
        map_jibral_castle_town_castle_gate.connect(map_jibral_castle_town, "Jibral Castle Town - Castle Gate to Jibral Castle Town")

        # Senior Minister's Hall
        map_senior_ministers_hall.connect(map_jibral_castle_throne_room, "Senior Minister's Hall to Jibral Castle - Throne Room")
        map_senior_ministers_hall.connect(map_jibral_castle_2f_hallway, "Senior Minister's Hall to Jibral Castle - 2F Hallway")

        # General Store - 2F
        map_general_store_2f.connect(map_general_store_1f, "General Store - 2F to General Store - 1F")

        # Farmer's House
        map_farmers_house.connect(map_pachess_town, "Farmer's House to Pachess Town")

        # Item Merchant's Tent
        map_item_merchants_tent.connect(map_talta_village_camp, "Item Merchant's Tent to Talta Village Camp")

        # Pachess Town
        map_pachess_town.connect(map_elders_house, "Pachess Town to Elder's House")
        map_pachess_town.connect(map_pacifists_house, "Pachess Town to Pacifist's House ")
        map_pachess_town.connect(map_lasercontrol_facility, "Pachess Town to Laser-Control Facility")
        map_pachess_town.connect(map_pachess_town, "Pachess Town to Pachess Town")
        map_pachess_town.connect(map_item_shop, "Pachess Town to Item Shop")
        map_pachess_town.connect(map_accessory_shop, "Pachess Town to Accessory Shop")
        map_pachess_town.connect(map_world_near_pachess_town, "Pachess Town to World - Near Pachess Town")
        map_pachess_town.connect(map_farmers_house, "Pachess Town to Farmer's House")
        map_pachess_town.connect(map_large_familys_house, "Pachess Town to Large Family's House")
        map_pachess_town.connect(map_mr_bederays_house, "Pachess Town to Mr. Bederay's House")
        map_pachess_town.connect(map_inn, "Pachess Town to Inn")
        map_pachess_town.connect(map_big_familys_house, "Pachess Town to Big Family's House")

        # Vase Workshop
        map_vase_workshop.connect(map_jibral_castle_town, "Vase Workshop to Jibral Castle Town")

        # World - Near Aurora Ruins
        map_world_near_aurora_ruins.connect(map_aurora_ruins, "World - Near Aurora Ruins to Aurora Ruins")
        map_world_near_aurora_ruins.connect(map_world_giant_ice_mountains, "World - Near Aurora Ruins to World - Giant Ice Mountains")

        # Jiro's Family Tent
        map_jiros_family_tent.connect(map_talta_village_camp, "Jiro's Family Tent to Talta Village Camp")

        # Rebuilding Garage
        map_rebuilding_garage.connect(map_baroy_town, "Rebuilding Garage to Baroy Town")

        # Baroy Town
        map_baroy_town.connect(map_baroy_town_gate_room, "Baroy Town to Baroy Town - Gate Room")
        map_baroy_town.connect(map_house_by_general_store, "Baroy Town to House by General Store")
        map_baroy_town.connect(map_rebuilding_garage, "Baroy Town to Rebuilding Garage")
        map_baroy_town.connect(map_inn_1f, "Baroy Town to Inn - 1F")
        map_baroy_town.connect(map_general_store_1f, "Baroy Town to General Store - 1F")
        map_baroy_town.connect(map_house_near_temple, "Baroy Town to House Near Temple")
        map_baroy_town.connect(map_laser_field, "Baroy Town to Laser Field")
        map_baroy_town.connect(map_waiting_room_1f, "Baroy Town to Waiting Room - 1F")
        map_baroy_town.connect(map_baroy_town_temple, "Baroy Town to Baroy Town - Temple")

        # World - Mechat Dock
        map_world_mechat_dock.connect(map_world_northern_lal_mountains, "World - Mechat Dock to World - Northern Lal Mountains")
        map_world_mechat_dock.connect(map_world_lal_highlands, "World - Mechat Dock to World - Lal Highlands")
        map_world_mechat_dock.connect(map_mechat_dock, "World - Mechat Dock to Mechat Dock")
        map_world_mechat_dock.connect(map_world_southern_lal_mountains, "World - Mechat Dock to World - Southern Lal Mountains")

        # World - Near Mechat Crash Site
        map_world_near_mechat_crash_site.connect(map_world_lago_village_south, "World - Near Mechat Crash Site to World - Lago Village - South")
        map_world_near_mechat_crash_site.connect(map_world_eastern_lot_wilderness, "World - Near Mechat Crash Site to World - Eastern Lot Wilderness ")
        map_world_near_mechat_crash_site.connect(map_world_sea, "World - Near Mechat Crash Site to World - Sea")
        map_world_near_mechat_crash_site.connect(map_mechat_crash_site, "World - Near Mechat Crash Site to Mechat Crash Site")
        map_world_near_mechat_crash_site.connect(map_lot_wilderness_east, "World - Near Mechat Crash Site to Lot Wilderness - East")

        # Waiting Room - 2F
        map_waiting_room_2f.connect(map_waiting_room_1f, "Waiting Room - 2F to Waiting Room - 1F")

        # Minister of State's Hall
        map_minister_of_states_hall.connect(map_jibral_castle_2f_hallway, "Minister of State's Hall to Jibral Castle - 2F Hallway")

        # House by the Fountain
        map_house_by_the_fountain.connect(map_jibral_castle_town, "House by the Fountain to Jibral Castle Town")

        # Old Man's House
        map_old_mans_house.connect(map_lago_village, "Old Man's House to Lago Village")
        map_old_mans_house.connect(map_noluta_village, "Old Man's House to Noluta Village")

        # Jibral Castle Town
        map_jibral_castle_town.connect(map_spell_and_accessory_shop, "Jibral Castle Town to Spell and Accessory Shop")
        map_jibral_castle_town.connect(map_cafe_jibral, "Jibral Castle Town to Cafe Jibral")
        map_jibral_castle_town.connect(map_inn_1f, "Jibral Castle Town to Inn - 1F")
        map_jibral_castle_town.connect(map_item_shop, "Jibral Castle Town to Item Shop")
        map_jibral_castle_town.connect(map_house_by_the_fountain, "Jibral Castle Town to House by the Fountain")
        map_jibral_castle_town.connect(map_rare_accessory_shop, "Jibral Castle Town to Rare Accessory Shop")
        map_jibral_castle_town.connect(map_jibral_castle_town_bell_tower, "Jibral Castle Town to Jibral Castle Town - Bell Tower")
        map_jibral_castle_town.connect(map_jibral_castle_town_castle_gate, "Jibral Castle Town to Jibral Castle Town - Castle Gate")
        map_jibral_castle_town.connect(map_vase_workshop, "Jibral Castle Town to Vase Workshop")
        map_jibral_castle_town.connect(map_bodyguards_office, "Jibral Castle Town to Bodyguard's Office")
        map_jibral_castle_town.connect(map_shady_room, "Jibral Castle Town to Shady Room")

        # Plant-Lover's House - 1F
        map_plantlovers_house_1f.connect(map_plantlovers_house_basement, "Plant-Lover's House - 1F to Plant-Lover's House - Basement")
        map_plantlovers_house_1f.connect(map_lago_village, "Plant-Lover's House - 1F to Lago Village")

        # World - Talta Mountains
        map_world_talta_mountains.connect(map_world_road_to_jibral, "World - Talta Mountains to World - Road to Jibral")
        map_world_talta_mountains.connect(map_world_mural_valley, "World - Talta Mountains to World - Mural Valley")
        map_world_talta_mountains.connect(map_world_sea, "World - Talta Mountains to World - Sea")
        map_world_talta_mountains.connect(map_world_coastal_road, "World - Talta Mountains to World - Coastal Road")
        map_world_talta_mountains.connect(map_world_near_ancient_ruins_forest, "World - Talta Mountains to World - Near Ancient Ruins - Forest")
        map_world_talta_mountains.connect(map_world_near_talta_village, "World - Talta Mountains to World - Near Talta Village")

        # Sura-Sura's Friend's House
        map_surasuras_friends_house.connect(map_alumaru_village, "Sura-Sura's Friend's House to Alumaru Village")

        # Jibral Castle - 1F Great Hall
        map_jibral_castle_1f_great_hall.connect(map_jibral_castle_throne_room, "Jibral Castle - 1F Great Hall to Jibral Castle - Throne Room")
        map_jibral_castle_1f_great_hall.connect(map_jibral_castle_town_bell_tower, "Jibral Castle - 1F Great Hall to Jibral Castle Town - Bell Tower")
        map_jibral_castle_1f_great_hall.connect(map_jibral_castle_2f_hallway, "Jibral Castle - 1F Great Hall to Jibral Castle - 2F Hallway")
        map_jibral_castle_1f_great_hall.connect(map_kitchen, "Jibral Castle - 1F Great Hall to Kitchen")
        map_jibral_castle_1f_great_hall.connect(map_jibral_castle_basement_hallway, "Jibral Castle - 1F Great Hall to Jibral Castle - Basement Hallway")

    if world.options.warpsanity == "warp_points":
        warps = world.get_region("Warp Points")

        # Warp Points
    if world.options.warpsanity == "warp_keys":
        warps = world.get_region("Warp Points")

        # Warp Points
    if world.options.warpsanity == "warp_points_and_keys":
        warps = world.get_region("Warp Points")

        # Warp Points
    if world.options.skillsanity == "no_requirements_global":
        class_assassin = world.get_region("Class Assassin")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_black_magic = world.get_region("Class Black Magic")
        class_generalist = world.get_region("Class Generalist")
        class_guardian = world.get_region("Class Guardian")
        class_monk = world.get_region("Class Monk")
        class_support_magic = world.get_region("Class Support Magic")
        class_sword_master = world.get_region("Class Sword Master")
        class_white_magic = world.get_region("Class White Magic")

        # Class Sword Master
        # Class Black Magic
        # Class Monk
        # Class Generalist
        # Class Guardian
        # Class Barrier Magic
        # Class White Magic
        # Class Assassin
        # Class Support Magic
    if world.options.skillsanity == "requires_rank_global":
        class_assassin = world.get_region("Class Assassin")
        class_barrier_magic = world.get_region("Class Barrier Magic")
        class_black_magic = world.get_region("Class Black Magic")
        class_generalist = world.get_region("Class Generalist")
        class_guardian = world.get_region("Class Guardian")
        class_monk = world.get_region("Class Monk")
        class_support_magic = world.get_region("Class Support Magic")
        class_sword_master = world.get_region("Class Sword Master")
        class_white_magic = world.get_region("Class White Magic")

        # Class Sword Master
        # Class Black Magic
        # Class Monk
        # Class Generalist
        # Class Guardian
        # Class Barrier Magic
        # Class White Magic
        # Class Assassin
        # Class Support Magic
    if world.options.skillsanity == "no_requirements_per_character":
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")

        # Class Support Magic - Marumaro
        # Class Black Magic - Jiro
        # Class Guardian - Kluke
        # Class Guardian - Marumaro
        # Class Monk - Shu
        # Class Generalist - Shu
        # Class Monk - Jiro
        # Class Generalist - Jiro
        # Class Generalist - Marumaro
        # Class Sword Master - Marumaro
        # Class Monk - Marumaro
        # Class Black Magic - Zola
        # Class Sword Master - Jiro
        # Class Monk - Kluke
        # Class Support Magic - Zola
        # Class White Magic - Marumaro
        # Class Assassin - Marumaro
        # Class White Magic - Kluke
        # Class Barrier Magic - Zola
        # Class Support Magic - Kluke
        # Class White Magic - Shu
        # Class Black Magic - Kluke
        # Class Assassin - Jiro
        # Class Assassin - Shu
        # Class Barrier Magic - Shu
        # Class White Magic - Zola
        # Class Barrier Magic - Kluke
        # Class Sword Master - Kluke
        # Class Support Magic - Shu
        # Class Sword Master - Shu
        # Class Monk - Zola
        # Class Barrier Magic - Jiro
        # Class Guardian - Shu
        # Class Generalist - Kluke
        # Class Black Magic - Shu
        # Class Assassin - Kluke
        # Class Barrier Magic - Marumaro
        # Class Guardian - Jiro
        # Class Sword Master - Zola
        # Class Assassin - Zola
        # Class Guardian - Zola
        # Class Generalist - Zola
        # Class White Magic - Jiro
        # Class Support Magic - Jiro
        # Class Black Magic - Marumaro
    if world.options.skillsanity == "requires_rank_per_character":
        class_assassin_jiro = world.get_region("Class Assassin - Jiro")
        class_assassin_kluke = world.get_region("Class Assassin - Kluke")
        class_assassin_marumaro = world.get_region("Class Assassin - Marumaro")
        class_assassin_shu = world.get_region("Class Assassin - Shu")
        class_assassin_zola = world.get_region("Class Assassin - Zola")
        class_barrier_magic_jiro = world.get_region("Class Barrier Magic - Jiro")
        class_barrier_magic_kluke = world.get_region("Class Barrier Magic - Kluke")
        class_barrier_magic_marumaro = world.get_region("Class Barrier Magic - Marumaro")
        class_barrier_magic_shu = world.get_region("Class Barrier Magic - Shu")
        class_barrier_magic_zola = world.get_region("Class Barrier Magic - Zola")
        class_black_magic_jiro = world.get_region("Class Black Magic - Jiro")
        class_black_magic_kluke = world.get_region("Class Black Magic - Kluke")
        class_black_magic_marumaro = world.get_region("Class Black Magic - Marumaro")
        class_black_magic_shu = world.get_region("Class Black Magic - Shu")
        class_black_magic_zola = world.get_region("Class Black Magic - Zola")
        class_generalist_jiro = world.get_region("Class Generalist - Jiro")
        class_generalist_kluke = world.get_region("Class Generalist - Kluke")
        class_generalist_marumaro = world.get_region("Class Generalist - Marumaro")
        class_generalist_shu = world.get_region("Class Generalist - Shu")
        class_generalist_zola = world.get_region("Class Generalist - Zola")
        class_guardian_jiro = world.get_region("Class Guardian - Jiro")
        class_guardian_kluke = world.get_region("Class Guardian - Kluke")
        class_guardian_marumaro = world.get_region("Class Guardian - Marumaro")
        class_guardian_shu = world.get_region("Class Guardian - Shu")
        class_guardian_zola = world.get_region("Class Guardian - Zola")
        class_monk_jiro = world.get_region("Class Monk - Jiro")
        class_monk_kluke = world.get_region("Class Monk - Kluke")
        class_monk_marumaro = world.get_region("Class Monk - Marumaro")
        class_monk_shu = world.get_region("Class Monk - Shu")
        class_monk_zola = world.get_region("Class Monk - Zola")
        class_support_magic_jiro = world.get_region("Class Support Magic - Jiro")
        class_support_magic_kluke = world.get_region("Class Support Magic - Kluke")
        class_support_magic_marumaro = world.get_region("Class Support Magic - Marumaro")
        class_support_magic_shu = world.get_region("Class Support Magic - Shu")
        class_support_magic_zola = world.get_region("Class Support Magic - Zola")
        class_sword_master_jiro = world.get_region("Class Sword Master - Jiro")
        class_sword_master_kluke = world.get_region("Class Sword Master - Kluke")
        class_sword_master_marumaro = world.get_region("Class Sword Master - Marumaro")
        class_sword_master_shu = world.get_region("Class Sword Master - Shu")
        class_sword_master_zola = world.get_region("Class Sword Master - Zola")
        class_white_magic_jiro = world.get_region("Class White Magic - Jiro")
        class_white_magic_kluke = world.get_region("Class White Magic - Kluke")
        class_white_magic_marumaro = world.get_region("Class White Magic - Marumaro")
        class_white_magic_shu = world.get_region("Class White Magic - Shu")
        class_white_magic_zola = world.get_region("Class White Magic - Zola")

        # Class Support Magic - Marumaro
        # Class Black Magic - Jiro
        # Class Guardian - Kluke
        # Class Guardian - Marumaro
        # Class Monk - Shu
        # Class Generalist - Shu
        # Class Monk - Jiro
        # Class Generalist - Jiro
        # Class Generalist - Marumaro
        # Class Sword Master - Marumaro
        # Class Monk - Marumaro
        # Class Black Magic - Zola
        # Class Sword Master - Jiro
        # Class Monk - Kluke
        # Class Support Magic - Zola
        # Class White Magic - Marumaro
        # Class Assassin - Marumaro
        # Class White Magic - Kluke
        # Class Barrier Magic - Zola
        # Class Support Magic - Kluke
        # Class White Magic - Shu
        # Class Black Magic - Kluke
        # Class Assassin - Jiro
        # Class Assassin - Shu
        # Class Barrier Magic - Shu
        # Class White Magic - Zola
        # Class Barrier Magic - Kluke
        # Class Sword Master - Kluke
        # Class Support Magic - Shu
        # Class Sword Master - Shu
        # Class Monk - Zola
        # Class Barrier Magic - Jiro
        # Class Guardian - Shu
        # Class Generalist - Kluke
        # Class Black Magic - Shu
        # Class Assassin - Kluke
        # Class Barrier Magic - Marumaro
        # Class Guardian - Jiro
        # Class Sword Master - Zola
        # Class Assassin - Zola
        # Class Guardian - Zola
        # Class Generalist - Zola
        # Class White Magic - Jiro
        # Class Support Magic - Jiro
        # Class Black Magic - Marumaro
