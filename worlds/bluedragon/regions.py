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


def create_and_connect_regions(world: BlueDragonWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: BlueDragonWorld) -> None:
    talta_village = Region("Talta Village", world.player, world.multiworld)
    sheep_tribe_camp_wilderness = Region("Sheep Tribe Camp - Wilderness", world.player, world.multiworld)
    lago_village = Region("Lago Village", world.player, world.multiworld)
    sheep_tribe_camp_forest = Region("Sheep Tribe Camp - Forest", world.player, world.multiworld)
    mechat_crash_site = Region("Mechat Crash Site", world.player, world.multiworld)
    mural_town = Region("Mural Town", world.player, world.multiworld)
    talta_village_camp = Region("Talta Village Camp", world.player, world.multiworld)
    jibral_castle_town_bell_tower = Region("Jibral Castle Town - Bell Tower", world.player, world.multiworld)
    jibral_castle_town = Region("Jibral Castle Town", world.player, world.multiworld)
    jibral_castle_town_castle_gate = Region("Jibral Castle Town - Castle Gate", world.player, world.multiworld)
    jibral_castle_basement_hallway = Region("Jibral Castle - Basement Hallway", world.player, world.multiworld)
    jibral_castle_inner_courtyard = Region("Jibral Castle - Inner Courtyard", world.player, world.multiworld)
    alumaru_village = Region("Alumaru Village", world.player, world.multiworld)
    baroy_town = Region("Baroy Town", world.player, world.multiworld)
    baroy_town_gate_room = Region("Baroy Town - Gate Room", world.player, world.multiworld)
    baroy_town_temple_basement = Region("Baroy Town - Temple Basement", world.player, world.multiworld)
    pachess_town = Region("Pachess Town", world.player, world.multiworld)
    devour_village = Region("Devour Village", world.player, world.multiworld)
    noluta_village = Region("Noluta Village", world.player, world.multiworld)
    kelaso_village = Region("Kelaso Village", world.player, world.multiworld)
    kelaso_village_underground = Region("Kelaso Village - Underground", world.player, world.multiworld)
    mecha_robo_cube = Region("Mecha Robo Cube", world.player, world.multiworld)
    sheep_tribe_camp_lal_mountains = Region("Sheep Tribe Camp - Lal Mountains", world.player, world.multiworld)
    jibral_castle_1f_great_hall = Region("Jibral Castle - 1F Great Hall", world.player, world.multiworld)
    lago_village_village_chiefs_house_basement = Region("Lago Village - Village Chief's House - Basement", world.player, world.multiworld)
    lago_village_old_mans_house = Region("Lago Village - Old Man's House", world.player, world.multiworld)
    lago_village_plantlovers_house_1f = Region("Lago Village - Plant-Lover's House - 1F", world.player, world.multiworld)
    lago_village_town_hall = Region("Lago Village - Town Hall", world.player, world.multiworld)
    lago_village_marumaros_house_1f = Region("Lago Village - Marumaro's House - 1F", world.player, world.multiworld)
    talta_village_private_house = Region("Talta Village - Private House", world.player, world.multiworld)
    talta_village_shus_house = Region("Talta Village - Shu's House", world.player, world.multiworld)
    talta_village_jiros_house_1f = Region("Talta Village - Jiro's House - 1F", world.player, world.multiworld)
    talta_village_jiros_house_2f = Region("Talta Village - Jiro's House - 2F", world.player, world.multiworld)
    talta_village_klukes_house_1f = Region("Talta Village - Kluke's House - 1F", world.player, world.multiworld)
    talta_village_item_shop = Region("Talta Village - Item Shop", world.player, world.multiworld)
    jibral_castle_town_bell_tower_shady_room = Region("Jibral Castle Town - Bell Tower - Shady Room", world.player, world.multiworld)
    jibral_castle_town_bell_tower_house_by_the_fountain = Region("Jibral Castle Town - Bell Tower - House by the Fountain", world.player, world.multiworld)
    jibral_castle_town_bell_tower_bodyguards_office = Region("Jibral Castle Town - Bell Tower - Bodyguard's Office", world.player, world.multiworld)
    jibral_castle_town_bell_tower_vase_workshop = Region("Jibral Castle Town - Bell Tower - Vase Workshop", world.player, world.multiworld)
    jibral_castle_town_bell_tower_spell_and_accessory_shop = Region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop", world.player, world.multiworld)
    jibral_castle_town_bell_tower_inn_1f = Region("Jibral Castle Town - Bell Tower - Inn - 1F", world.player, world.multiworld)
    jibral_castle_town_bell_tower_inn_2f = Region("Jibral Castle Town - Bell Tower - Inn - 2F", world.player, world.multiworld)
    jibral_castle_town_bell_tower_item_shop = Region("Jibral Castle Town - Bell Tower - Item Shop", world.player, world.multiworld)
    jibral_castle_town_bell_tower_cafe_jibral = Region("Jibral Castle Town - Bell Tower - Cafe Jibral", world.player, world.multiworld)
    jibral_castle_1f_great_hall_kitchen = Region("Jibral Castle - 1F Great Hall - Kitchen", world.player, world.multiworld)
    jibral_castle_1f_great_hall_guest_quarters = Region("Jibral Castle - 1F Great Hall - Guest Quarters", world.player, world.multiworld)
    jibral_castle_1f_great_hall_blademasters_waiting_quarters = Region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters", world.player, world.multiworld)
    jibral_castle_1f_great_hall_minister_of_states_hall = Region("Jibral Castle - 1F Great Hall - Minister of State's Hall", world.player, world.multiworld)
    jibral_castle_1f_great_hall_senior_ministers_hall = Region("Jibral Castle - 1F Great Hall - Senior Minister's Hall", world.player, world.multiworld)
    jibral_castle_1f_great_hall_zolas_quarters = Region("Jibral Castle - 1F Great Hall - Zola's Quarters", world.player, world.multiworld)
    jibral_castle_1f_great_hall_kings_quarters = Region("Jibral Castle - 1F Great Hall - King's Quarters", world.player, world.multiworld)
    jibral_castle_1f_great_hall_soldiers_waiting_quarters = Region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters", world.player, world.multiworld)
    jibral_castle_1f_great_hall_eternal_engine_lab = Region("Jibral Castle - 1F Great Hall - Eternal Engine Lab", world.player, world.multiworld)
    jibral_castle_1f_great_hall_lounge = Region("Jibral Castle - 1F Great Hall - Lounge", world.player, world.multiworld)
    alumaru_village_surasuras_friends_house = Region("Alumaru Village - Sura-Sura's Friend's House", world.player, world.multiworld)
    alumaru_village_scholars_house = Region("Alumaru Village - Scholar's House", world.player, world.multiworld)
    alumaru_village_inn_2f = Region("Alumaru Village - Inn - 2F", world.player, world.multiworld)
    baroy_town_waiting_room_1f = Region("Baroy Town - Waiting Room - 1F", world.player, world.multiworld)
    baroy_town_waiting_room_2f = Region("Baroy Town - Waiting Room - 2F", world.player, world.multiworld)
    baroy_town_house_near_temple = Region("Baroy Town - House Near Temple", world.player, world.multiworld)
    baroy_town_house_by_general_store = Region("Baroy Town - House by General Store", world.player, world.multiworld)
    baroy_town_rebuilding_garage = Region("Baroy Town - Rebuilding Garage", world.player, world.multiworld)
    baroy_town_inn_2f = Region("Baroy Town - Inn - 2F", world.player, world.multiworld)
    baroy_town_maintenance_room = Region("Baroy Town - Maintenance Room", world.player, world.multiworld)
    baroy_town_control_room = Region("Baroy Town - Control Room", world.player, world.multiworld)
    pachess_town_pacifists_house = Region("Pachess Town - Pacifist's House", world.player, world.multiworld)
    pachess_town_mr_bederays_house = Region("Pachess Town - Mr. Bederay's House", world.player, world.multiworld)
    pachess_town_large_familys_house = Region("Pachess Town - Large Family's House", world.player, world.multiworld)
    pachess_town_inn = Region("Pachess Town - Inn", world.player, world.multiworld)
    pachess_town_elders_house = Region("Pachess Town - Elder's House", world.player, world.multiworld)
    devour_village_old_ladys_house_1f = Region("Devour Village - Old Lady's House - 1F", world.player, world.multiworld)
    devour_village_old_ladys_house_2f = Region("Devour Village - Old Lady's House - 2F", world.player, world.multiworld)
    devour_village_inn = Region("Devour Village - Inn", world.player, world.multiworld)
    devour_village_private_house = Region("Devour Village - Private House", world.player, world.multiworld)
    devour_village_private_house_village_outskirts = Region("Devour Village - Private House - Village Outskirts", world.player, world.multiworld)
    noluta_village_old_mans_house = Region("Noluta Village - Old Man's House", world.player, world.multiworld)
    noluta_village_frados_house = Region("Noluta Village - Frado's House", world.player, world.multiworld)
    noluta_village_inn = Region("Noluta Village - Inn", world.player, world.multiworld)
    kelaso_village_feenus_house = Region("Kelaso Village - Feenu's House", world.player, world.multiworld)
    kelaso_village_inn = Region("Kelaso Village - Inn", world.player, world.multiworld)
    kelaso_village_kelaso_lodge = Region("Kelaso Village - Kelaso Lodge", world.player, world.multiworld)
    noluta_village_item_shop = Region("Noluta Village - Item Shop", world.player, world.multiworld)
    noluta_village_spell_and_accessory_shop = Region("Noluta Village - Spell and Accessory Shop", world.player, world.multiworld)
    pachess_town_big_familys_house = Region("Pachess Town - Big Family's House", world.player, world.multiworld)
    talta_village_inn = Region("Talta Village - Inn", world.player, world.multiworld)
    jibral_castle_town_inn_2f = Region("Jibral Castle Town - Inn - 2F", world.player, world.multiworld)
    ancient_ruins_caverns = Region("Ancient Ruins - Caverns", world.player, world.multiworld)
    flying_fortress = Region("Flying Fortress", world.player, world.multiworld)
    lot_wilderness_east = Region("Lot Wilderness - East", world.player, world.multiworld)
    lot_wilderness_west = Region("Lot Wilderness - West", world.player, world.multiworld)
    drill_machine_1f = Region("Drill Machine - 1F", world.player, world.multiworld)
    drill_machine_2f = Region("Drill Machine - 2F", world.player, world.multiworld)
    ancient_hospital_ruins_1f = Region("Ancient Hospital Ruins - 1F", world.player, world.multiworld)
    ancient_hospital_ruins_2f = Region("Ancient Hospital Ruins - 2F", world.player, world.multiworld)
    head_doctors_room = Region("Head Doctor's Room", world.player, world.multiworld)
    ancient_hospital_ruins_3f = Region("Ancient Hospital Ruins - 3F", world.player, world.multiworld)
    ancient_hospital_ruins_hall = Region("Ancient Hospital Ruins - Hall", world.player, world.multiworld)
    ancient_hospital_ruins_urn_room = Region("Ancient Hospital Ruins - Urn Room", world.player, world.multiworld)
    ancient_hospital_ruins_entrance = Region("Ancient Hospital Ruins - Entrance", world.player, world.multiworld)
    undersea_caverns = Region("Undersea Caverns", world.player, world.multiworld)
    forest_of_the_dead = Region("Forest of the Dead", world.player, world.multiworld)
    gul_mountains = Region("Gul Mountains", world.player, world.multiworld)
    mural_valley_west = Region("Mural Valley - West", world.player, world.multiworld)
    mural_valley_east = Region("Mural Valley - East", world.player, world.multiworld)
    road_to_jibral = Region("Road to Jibral", world.player, world.multiworld)
    flying_fortress_1f = Region("Flying Fortress - 1F", world.player, world.multiworld)
    flying_fortress_2f = Region("Flying Fortress - 2F", world.player, world.multiworld)
    laser_field = Region("Laser Field", world.player, world.multiworld)
    underground_river = Region("Underground River", world.player, world.multiworld)
    ancient_factory = Region("Ancient Factory", world.player, world.multiworld)
    wire_highlands = Region("Wire Highlands", world.player, world.multiworld)
    ancient_prison_moat = Region("Ancient Prison - Moat", world.player, world.multiworld)
    pachess_town_underground = Region("Pachess Town - Underground", world.player, world.multiworld)
    nenes_fortress_1f_hallway = Region("Nene's Fortress - 1F Hallway", world.player, world.multiworld)
    nenes_fortress_2f_hallway = Region("Nene's Fortress - 2F Hallway", world.player, world.multiworld)
    nenes_fortress_3f_hallway = Region("Nene's Fortress - 3F Hallway", world.player, world.multiworld)
    nenes_fortress_4f_hallway = Region("Nene's Fortress - 4F Hallway", world.player, world.multiworld)
    nenes_fortress_5f_hallway = Region("Nene's Fortress - 5F Hallway", world.player, world.multiworld)
    devour_forest = Region("Devour Forest", world.player, world.multiworld)
    ancient_ruins_forest = Region("Ancient Ruins - Forest", world.player, world.multiworld)
    sea_cube_level_1 = Region("Sea Cube - Level 1", world.player, world.multiworld)
    sea_cube_level_2 = Region("Sea Cube - Level 2", world.player, world.multiworld)
    sea_cube_level_3 = Region("Sea Cube - Level 3", world.player, world.multiworld)
    sea_cube_deepest_area = Region("Sea Cube - Deepest Area", world.player, world.multiworld)
    sea_cube_hall = Region("Sea Cube - Hall", world.player, world.multiworld)
    mecha_base_1f = Region("Mecha Base - 1F", world.player, world.multiworld)
    mecha_base_2f = Region("Mecha Base - 2F", world.player, world.multiworld)
    mecha_base_3f = Region("Mecha Base - 3F", world.player, world.multiworld)
    mecha_base_4f = Region("Mecha Base - 4F", world.player, world.multiworld)
    mecha_base_top_floor = Region("Mecha Base - Top Floor", world.player, world.multiworld)
    upper_mecha_base_1f = Region("Upper Mecha Base - 1F", world.player, world.multiworld)
    upper_mecha_base_2f = Region("Upper Mecha Base - 2F", world.player, world.multiworld)
    upper_mecha_base_3f = Region("Upper Mecha Base - 3F", world.player, world.multiworld)
    upper_mecha_base_4f = Region("Upper Mecha Base - 4F", world.player, world.multiworld)
    upper_mecha_base_top_floor = Region("Upper Mecha Base - Top Floor", world.player, world.multiworld)
    primitive_cube = Region("Primitive Cube", world.player, world.multiworld)
    primitive_cube_level_1 = Region("Primitive Cube - Level 1", world.player, world.multiworld)
    primitive_cube_level_2 = Region("Primitive Cube - Level 2", world.player, world.multiworld)
    primitive_cube_cauldron_chamber = Region("Primitive Cube - Cauldron Chamber", world.player, world.multiworld)
    aurora_ruins = Region("Aurora Ruins", world.player, world.multiworld)
    exile_forest_caverns = Region("Exile Forest - Caverns", world.player, world.multiworld)
    treasure_storehouse_1b = Region("Treasure Storehouse - 1B", world.player, world.multiworld)
    treasure_storehouse_2b = Region("Treasure Storehouse - 2B", world.player, world.multiworld)
    treasure_storehouse = Region("Treasure Storehouse", world.player, world.multiworld)
    world_map = Region("World Map", world.player, world.multiworld)

    regions = [
        talta_village,
        sheep_tribe_camp_wilderness,
        lago_village,
        sheep_tribe_camp_forest,
        mechat_crash_site,
        mural_town,
        talta_village_camp,
        jibral_castle_town_bell_tower,
        jibral_castle_town,
        jibral_castle_town_castle_gate,
        jibral_castle_basement_hallway,
        jibral_castle_inner_courtyard,
        alumaru_village,
        baroy_town,
        baroy_town_gate_room,
        baroy_town_temple_basement,
        pachess_town,
        devour_village,
        noluta_village,
        kelaso_village,
        kelaso_village_underground,
        mecha_robo_cube,
        sheep_tribe_camp_lal_mountains,
        jibral_castle_1f_great_hall,
        lago_village_village_chiefs_house_basement,
        lago_village_old_mans_house,
        lago_village_plantlovers_house_1f,
        lago_village_town_hall,
        lago_village_marumaros_house_1f,
        talta_village_private_house,
        talta_village_shus_house,
        talta_village_jiros_house_1f,
        talta_village_jiros_house_2f,
        talta_village_klukes_house_1f,
        talta_village_item_shop,
        jibral_castle_town_bell_tower_shady_room,
        jibral_castle_town_bell_tower_house_by_the_fountain,
        jibral_castle_town_bell_tower_bodyguards_office,
        jibral_castle_town_bell_tower_vase_workshop,
        jibral_castle_town_bell_tower_spell_and_accessory_shop,
        jibral_castle_town_bell_tower_inn_1f,
        jibral_castle_town_bell_tower_inn_2f,
        jibral_castle_town_bell_tower_item_shop,
        jibral_castle_town_bell_tower_cafe_jibral,
        jibral_castle_1f_great_hall_kitchen,
        jibral_castle_1f_great_hall_guest_quarters,
        jibral_castle_1f_great_hall_blademasters_waiting_quarters,
        jibral_castle_1f_great_hall_minister_of_states_hall,
        jibral_castle_1f_great_hall_senior_ministers_hall,
        jibral_castle_1f_great_hall_zolas_quarters,
        jibral_castle_1f_great_hall_kings_quarters,
        jibral_castle_1f_great_hall_soldiers_waiting_quarters,
        jibral_castle_1f_great_hall_eternal_engine_lab,
        jibral_castle_1f_great_hall_lounge,
        alumaru_village_surasuras_friends_house,
        alumaru_village_scholars_house,
        alumaru_village_inn_2f,
        baroy_town_waiting_room_1f,
        baroy_town_waiting_room_2f,
        baroy_town_house_near_temple,
        baroy_town_house_by_general_store,
        baroy_town_rebuilding_garage,
        baroy_town_inn_2f,
        baroy_town_maintenance_room,
        baroy_town_control_room,
        pachess_town_pacifists_house,
        pachess_town_mr_bederays_house,
        pachess_town_large_familys_house,
        pachess_town_inn,
        pachess_town_elders_house,
        devour_village_old_ladys_house_1f,
        devour_village_old_ladys_house_2f,
        devour_village_inn,
        devour_village_private_house,
        devour_village_private_house_village_outskirts,
        noluta_village_old_mans_house,
        noluta_village_frados_house,
        noluta_village_inn,
        kelaso_village_feenus_house,
        kelaso_village_inn,
        kelaso_village_kelaso_lodge,
        noluta_village_item_shop,
        noluta_village_spell_and_accessory_shop,
        pachess_town_big_familys_house,
        talta_village_inn,
        jibral_castle_town_inn_2f,
        ancient_ruins_caverns,
        flying_fortress,
        lot_wilderness_east,
        lot_wilderness_west,
        drill_machine_1f,
        drill_machine_2f,
        ancient_hospital_ruins_1f,
        ancient_hospital_ruins_2f,
        head_doctors_room,
        ancient_hospital_ruins_3f,
        ancient_hospital_ruins_hall,
        ancient_hospital_ruins_urn_room,
        ancient_hospital_ruins_entrance,
        undersea_caverns,
        forest_of_the_dead,
        gul_mountains,
        mural_valley_west,
        mural_valley_east,
        road_to_jibral,
        flying_fortress_1f,
        flying_fortress_2f,
        laser_field,
        underground_river,
        ancient_factory,
        wire_highlands,
        ancient_prison_moat,
        pachess_town_underground,
        nenes_fortress_1f_hallway,
        nenes_fortress_2f_hallway,
        nenes_fortress_3f_hallway,
        nenes_fortress_4f_hallway,
        nenes_fortress_5f_hallway,
        devour_forest,
        ancient_ruins_forest,
        sea_cube_level_1,
        sea_cube_level_2,
        sea_cube_level_3,
        sea_cube_deepest_area,
        sea_cube_hall,
        mecha_base_1f,
        mecha_base_2f,
        mecha_base_3f,
        mecha_base_4f,
        mecha_base_top_floor,
        upper_mecha_base_1f,
        upper_mecha_base_2f,
        upper_mecha_base_3f,
        upper_mecha_base_4f,
        upper_mecha_base_top_floor,
        primitive_cube,
        primitive_cube_level_1,
        primitive_cube_level_2,
        primitive_cube_cauldron_chamber,
        aurora_ruins,
        exile_forest_caverns,
        treasure_storehouse_1b,
        treasure_storehouse_2b,
        treasure_storehouse,
        world_map,
    ]

    world.multiworld.regions += regions


def connect_regions(world: BlueDragonWorld) -> None:
    talta_village = world.get_region("Talta Village")
    sheep_tribe_camp_wilderness = world.get_region("Sheep Tribe Camp - Wilderness")
    lago_village = world.get_region("Lago Village")
    sheep_tribe_camp_forest = world.get_region("Sheep Tribe Camp - Forest")
    mechat_crash_site = world.get_region("Mechat Crash Site")
    mural_town = world.get_region("Mural Town")
    talta_village_camp = world.get_region("Talta Village Camp")
    jibral_castle_town_bell_tower = world.get_region("Jibral Castle Town - Bell Tower")
    jibral_castle_town = world.get_region("Jibral Castle Town")
    jibral_castle_town_castle_gate = world.get_region("Jibral Castle Town - Castle Gate")
    jibral_castle_basement_hallway = world.get_region("Jibral Castle - Basement Hallway")
    jibral_castle_inner_courtyard = world.get_region("Jibral Castle - Inner Courtyard")
    alumaru_village = world.get_region("Alumaru Village")
    baroy_town = world.get_region("Baroy Town")
    baroy_town_gate_room = world.get_region("Baroy Town - Gate Room")
    baroy_town_temple_basement = world.get_region("Baroy Town - Temple Basement")
    pachess_town = world.get_region("Pachess Town")
    devour_village = world.get_region("Devour Village")
    noluta_village = world.get_region("Noluta Village")
    kelaso_village = world.get_region("Kelaso Village")
    kelaso_village_underground = world.get_region("Kelaso Village - Underground")
    mecha_robo_cube = world.get_region("Mecha Robo Cube")
    sheep_tribe_camp_lal_mountains = world.get_region("Sheep Tribe Camp - Lal Mountains")
    jibral_castle_1f_great_hall = world.get_region("Jibral Castle - 1F Great Hall")
    lago_village_village_chiefs_house_basement = world.get_region("Lago Village - Village Chief's House - Basement")
    lago_village_old_mans_house = world.get_region("Lago Village - Old Man's House")
    lago_village_plantlovers_house_1f = world.get_region("Lago Village - Plant-Lover's House - 1F")
    lago_village_town_hall = world.get_region("Lago Village - Town Hall")
    lago_village_marumaros_house_1f = world.get_region("Lago Village - Marumaro's House - 1F")
    talta_village_private_house = world.get_region("Talta Village - Private House")
    talta_village_shus_house = world.get_region("Talta Village - Shu's House")
    talta_village_jiros_house_1f = world.get_region("Talta Village - Jiro's House - 1F")
    talta_village_jiros_house_2f = world.get_region("Talta Village - Jiro's House - 2F")
    talta_village_klukes_house_1f = world.get_region("Talta Village - Kluke's House - 1F")
    talta_village_item_shop = world.get_region("Talta Village - Item Shop")
    jibral_castle_town_bell_tower_shady_room = world.get_region("Jibral Castle Town - Bell Tower - Shady Room")
    jibral_castle_town_bell_tower_house_by_the_fountain = world.get_region("Jibral Castle Town - Bell Tower - House by the Fountain")
    jibral_castle_town_bell_tower_bodyguards_office = world.get_region("Jibral Castle Town - Bell Tower - Bodyguard's Office")
    jibral_castle_town_bell_tower_vase_workshop = world.get_region("Jibral Castle Town - Bell Tower - Vase Workshop")
    jibral_castle_town_bell_tower_spell_and_accessory_shop = world.get_region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop")
    jibral_castle_town_bell_tower_inn_1f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 1F")
    jibral_castle_town_bell_tower_inn_2f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 2F")
    jibral_castle_town_bell_tower_item_shop = world.get_region("Jibral Castle Town - Bell Tower - Item Shop")
    jibral_castle_town_bell_tower_cafe_jibral = world.get_region("Jibral Castle Town - Bell Tower - Cafe Jibral")
    jibral_castle_1f_great_hall_kitchen = world.get_region("Jibral Castle - 1F Great Hall - Kitchen")
    jibral_castle_1f_great_hall_guest_quarters = world.get_region("Jibral Castle - 1F Great Hall - Guest Quarters")
    jibral_castle_1f_great_hall_blademasters_waiting_quarters = world.get_region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters")
    jibral_castle_1f_great_hall_minister_of_states_hall = world.get_region("Jibral Castle - 1F Great Hall - Minister of State's Hall")
    jibral_castle_1f_great_hall_senior_ministers_hall = world.get_region("Jibral Castle - 1F Great Hall - Senior Minister's Hall")
    jibral_castle_1f_great_hall_zolas_quarters = world.get_region("Jibral Castle - 1F Great Hall - Zola's Quarters")
    jibral_castle_1f_great_hall_kings_quarters = world.get_region("Jibral Castle - 1F Great Hall - King's Quarters")
    jibral_castle_1f_great_hall_soldiers_waiting_quarters = world.get_region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters")
    jibral_castle_1f_great_hall_eternal_engine_lab = world.get_region("Jibral Castle - 1F Great Hall - Eternal Engine Lab")
    jibral_castle_1f_great_hall_lounge = world.get_region("Jibral Castle - 1F Great Hall - Lounge")
    alumaru_village_surasuras_friends_house = world.get_region("Alumaru Village - Sura-Sura's Friend's House")
    alumaru_village_scholars_house = world.get_region("Alumaru Village - Scholar's House")
    alumaru_village_inn_2f = world.get_region("Alumaru Village - Inn - 2F")
    baroy_town_waiting_room_1f = world.get_region("Baroy Town - Waiting Room - 1F")
    baroy_town_waiting_room_2f = world.get_region("Baroy Town - Waiting Room - 2F")
    baroy_town_house_near_temple = world.get_region("Baroy Town - House Near Temple")
    baroy_town_house_by_general_store = world.get_region("Baroy Town - House by General Store")
    baroy_town_rebuilding_garage = world.get_region("Baroy Town - Rebuilding Garage")
    baroy_town_inn_2f = world.get_region("Baroy Town - Inn - 2F")
    baroy_town_maintenance_room = world.get_region("Baroy Town - Maintenance Room")
    baroy_town_control_room = world.get_region("Baroy Town - Control Room")
    pachess_town_pacifists_house = world.get_region("Pachess Town - Pacifist's House")
    pachess_town_mr_bederays_house = world.get_region("Pachess Town - Mr. Bederay's House")
    pachess_town_large_familys_house = world.get_region("Pachess Town - Large Family's House")
    pachess_town_inn = world.get_region("Pachess Town - Inn")
    pachess_town_elders_house = world.get_region("Pachess Town - Elder's House")
    devour_village_old_ladys_house_1f = world.get_region("Devour Village - Old Lady's House - 1F")
    devour_village_old_ladys_house_2f = world.get_region("Devour Village - Old Lady's House - 2F")
    devour_village_inn = world.get_region("Devour Village - Inn")
    devour_village_private_house = world.get_region("Devour Village - Private House")
    devour_village_private_house_village_outskirts = world.get_region("Devour Village - Private House - Village Outskirts")
    noluta_village_old_mans_house = world.get_region("Noluta Village - Old Man's House")
    noluta_village_frados_house = world.get_region("Noluta Village - Frado's House")
    noluta_village_inn = world.get_region("Noluta Village - Inn")
    kelaso_village_feenus_house = world.get_region("Kelaso Village - Feenu's House")
    kelaso_village_inn = world.get_region("Kelaso Village - Inn")
    kelaso_village_kelaso_lodge = world.get_region("Kelaso Village - Kelaso Lodge")
    noluta_village_item_shop = world.get_region("Noluta Village - Item Shop")
    noluta_village_spell_and_accessory_shop = world.get_region("Noluta Village - Spell and Accessory Shop")
    pachess_town_big_familys_house = world.get_region("Pachess Town - Big Family's House")
    talta_village_inn = world.get_region("Talta Village - Inn")
    jibral_castle_town_inn_2f = world.get_region("Jibral Castle Town - Inn - 2F")
    ancient_ruins_caverns = world.get_region("Ancient Ruins - Caverns")
    flying_fortress = world.get_region("Flying Fortress")
    lot_wilderness_east = world.get_region("Lot Wilderness - East")
    lot_wilderness_west = world.get_region("Lot Wilderness - West")
    drill_machine_1f = world.get_region("Drill Machine - 1F")
    drill_machine_2f = world.get_region("Drill Machine - 2F")
    ancient_hospital_ruins_1f = world.get_region("Ancient Hospital Ruins - 1F")
    ancient_hospital_ruins_2f = world.get_region("Ancient Hospital Ruins - 2F")
    head_doctors_room = world.get_region("Head Doctor's Room")
    ancient_hospital_ruins_3f = world.get_region("Ancient Hospital Ruins - 3F")
    ancient_hospital_ruins_hall = world.get_region("Ancient Hospital Ruins - Hall")
    ancient_hospital_ruins_urn_room = world.get_region("Ancient Hospital Ruins - Urn Room")
    ancient_hospital_ruins_entrance = world.get_region("Ancient Hospital Ruins - Entrance")
    undersea_caverns = world.get_region("Undersea Caverns")
    forest_of_the_dead = world.get_region("Forest of the Dead")
    gul_mountains = world.get_region("Gul Mountains")
    mural_valley_west = world.get_region("Mural Valley - West")
    mural_valley_east = world.get_region("Mural Valley - East")
    road_to_jibral = world.get_region("Road to Jibral")
    flying_fortress_1f = world.get_region("Flying Fortress - 1F")
    flying_fortress_2f = world.get_region("Flying Fortress - 2F")
    laser_field = world.get_region("Laser Field")
    underground_river = world.get_region("Underground River")
    ancient_factory = world.get_region("Ancient Factory")
    wire_highlands = world.get_region("Wire Highlands")
    ancient_prison_moat = world.get_region("Ancient Prison - Moat")
    pachess_town_underground = world.get_region("Pachess Town - Underground")
    nenes_fortress_1f_hallway = world.get_region("Nene's Fortress - 1F Hallway")
    nenes_fortress_2f_hallway = world.get_region("Nene's Fortress - 2F Hallway")
    nenes_fortress_3f_hallway = world.get_region("Nene's Fortress - 3F Hallway")
    nenes_fortress_4f_hallway = world.get_region("Nene's Fortress - 4F Hallway")
    nenes_fortress_5f_hallway = world.get_region("Nene's Fortress - 5F Hallway")
    devour_forest = world.get_region("Devour Forest")
    ancient_ruins_forest = world.get_region("Ancient Ruins - Forest")
    sea_cube_level_1 = world.get_region("Sea Cube - Level 1")
    sea_cube_level_2 = world.get_region("Sea Cube - Level 2")
    sea_cube_level_3 = world.get_region("Sea Cube - Level 3")
    sea_cube_deepest_area = world.get_region("Sea Cube - Deepest Area")
    sea_cube_hall = world.get_region("Sea Cube - Hall")
    mecha_base_1f = world.get_region("Mecha Base - 1F")
    mecha_base_2f = world.get_region("Mecha Base - 2F")
    mecha_base_3f = world.get_region("Mecha Base - 3F")
    mecha_base_4f = world.get_region("Mecha Base - 4F")
    mecha_base_top_floor = world.get_region("Mecha Base - Top Floor")
    upper_mecha_base_1f = world.get_region("Upper Mecha Base - 1F")
    upper_mecha_base_2f = world.get_region("Upper Mecha Base - 2F")
    upper_mecha_base_3f = world.get_region("Upper Mecha Base - 3F")
    upper_mecha_base_4f = world.get_region("Upper Mecha Base - 4F")
    upper_mecha_base_top_floor = world.get_region("Upper Mecha Base - Top Floor")
    primitive_cube = world.get_region("Primitive Cube")
    primitive_cube_level_1 = world.get_region("Primitive Cube - Level 1")
    primitive_cube_level_2 = world.get_region("Primitive Cube - Level 2")
    primitive_cube_cauldron_chamber = world.get_region("Primitive Cube - Cauldron Chamber")
    aurora_ruins = world.get_region("Aurora Ruins")
    exile_forest_caverns = world.get_region("Exile Forest - Caverns")
    treasure_storehouse_1b = world.get_region("Treasure Storehouse - 1B")
    treasure_storehouse_2b = world.get_region("Treasure Storehouse - 2B")
    treasure_storehouse = world.get_region("Treasure Storehouse")
    world_map = world.get_region("World Map")