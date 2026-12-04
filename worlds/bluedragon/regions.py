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
    sheep_tribe_camp__wilderness = Region("Sheep Tribe Camp - Wilderness", world.player, world.multiworld)
    lago_village = Region("Lago Village", world.player, world.multiworld)
    sheep_tribe_camp__forest = Region("Sheep Tribe Camp - Forest", world.player, world.multiworld)
    mechat_crash_site = Region("Mechat Crash Site", world.player, world.multiworld)
    moire_village = Region("Moire Village", world.player, world.multiworld)
    talta_village_camp = Region("Talta Village Camp", world.player, world.multiworld)
    jibral_castle = Region("Jibral Castle", world.player, world.multiworld)
    jibral_castle_town = Region("Jibral Castle Town", world.player, world.multiworld)
    jibral_castle_town__castle_gate = Region("Jibral Castle Town - Castle Gate", world.player, world.multiworld)
    jibral_castle__basement_hallway = Region("Jibral Castle - Basement Hallway", world.player, world.multiworld)
    jibral_castle__inner_courtyard = Region("Jibral Castle - Inner Courtyard", world.player, world.multiworld)
    alumaru_village = Region("Alumaru Village", world.player, world.multiworld)
    baroy_town = Region("Baroy Town", world.player, world.multiworld)
    baroy_town__gate_room = Region("Baroy Town - Gate Room", world.player, world.multiworld)
    baroy_town__temple_basement = Region("Baroy Town - Temple Basement", world.player, world.multiworld)
    paches_town = Region("Paches Town", world.player, world.multiworld)
    devour_village = Region("Devour Village", world.player, world.multiworld)
    noluta_village = Region("Noluta Village", world.player, world.multiworld)
    kelaso_village = Region("Kelaso Village", world.player, world.multiworld)
    kelaso_village__underground = Region("Kelaso Village - Underground", world.player, world.multiworld)
    mecha_robo_cube = Region("Mecha Robo Cube", world.player, world.multiworld)
    sheep_tribe_camp__lal_mountains = Region("Sheep Tribe Camp - Lal Mountains", world.player, world.multiworld)
    jibral_castle__1f_great_hall = Region("Jibral Castle - 1F Great Hall", world.player, world.multiworld)
    tata_village = Region("Tata Village", world.player, world.multiworld)
    village_chiefs_house__basement = Region("Village Chief's House - Basement", world.player, world.multiworld)
    old_mans_house = Region("Old Man's House", world.player, world.multiworld)
    plantlovers_house__1f = Region("Plant-Lover's House - 1F", world.player, world.multiworld)
    town_hall = Region("Town Hall", world.player, world.multiworld)
    marumaros_house__1f = Region("Marumaro's House - 1F", world.player, world.multiworld)
    private_house = Region("Private House", world.player, world.multiworld)
    shus_house = Region("Shu's House", world.player, world.multiworld)
    jiros_house__1f = Region("Jiro's House - 1F", world.player, world.multiworld)
    jiros_house__2f = Region("Jiro's House - 2F", world.player, world.multiworld)
    klukes_house__1f = Region("Kluke's House - 1F", world.player, world.multiworld)
    inn = Region("Inn", world.player, world.multiworld)
    shady_room = Region("Shady Room", world.player, world.multiworld)
    house_by_the_fountain = Region("House by the Fountain", world.player, world.multiworld)
    bodyguards_office = Region("Bodyguard's Office", world.player, world.multiworld)
    vase_workshop = Region("Vase Workshop", world.player, world.multiworld)
    spell_and_accessory_shop = Region("Spell and Accessory Shop", world.player, world.multiworld)
    inn__1f = Region("Inn - 1F", world.player, world.multiworld)
    inn__2f = Region("Inn - 2F", world.player, world.multiworld)
    item_shop = Region("Item Shop", world.player, world.multiworld)
    cafe_jibral = Region("Cafe Jibral", world.player, world.multiworld)
    kitchen = Region("Kitchen", world.player, world.multiworld)
    guest_quarters = Region("Guest Quarters", world.player, world.multiworld)
    blademasters_waiting_quarters = Region("Blademasters' Waiting Quarters", world.player, world.multiworld)
    minister_of_states_hall = Region("Minister of State's Hall", world.player, world.multiworld)
    senior_ministers_hall = Region("Senior Minister's Hall", world.player, world.multiworld)
    zolas_bathroom = Region("Zola's Bathroom", world.player, world.multiworld)
    kings_quarters = Region("King's Quarters", world.player, world.multiworld)
    soldiers_waiting_quarters = Region("Soldiers' Waiting Quarters", world.player, world.multiworld)
    eternal_engine_lab = Region("Eternal Engine Lab", world.player, world.multiworld)
    lounge = Region("Lounge", world.player, world.multiworld)
    surasuras_friends_house = Region("Sura-Sura's Friend's House", world.player, world.multiworld)
    scholars_house = Region("Scholar's House", world.player, world.multiworld)
    waiting_room__1f = Region("Waiting Room - 1F", world.player, world.multiworld)
    waiting_room__2f = Region("Waiting Room - 2F", world.player, world.multiworld)
    house_near_temple = Region("House Near Temple", world.player, world.multiworld)
    house_by_general_store = Region("House by General Store", world.player, world.multiworld)
    rebuilding_garage = Region("Rebuilding Garage", world.player, world.multiworld)
    maintenance_room = Region("Maintenance Room", world.player, world.multiworld)
    control_room = Region("Control Room", world.player, world.multiworld)
    pacifists_house = Region("Pacifist's House", world.player, world.multiworld)
    mr_bederays_house = Region("Mr. Bederay's House", world.player, world.multiworld)
    large_familys_house = Region("Large Family's House", world.player, world.multiworld)
    inn__guest_room = Region("Inn - Guest Room", world.player, world.multiworld)
    elders_house__bedroom = Region("Elder's House - Bedroom", world.player, world.multiworld)
    old_ladys_house__1f = Region("Old Lady's House - 1F", world.player, world.multiworld)
    old_ladys_house__2f = Region("Old Lady's House - 2F", world.player, world.multiworld)
    private_house__village_outskirts = Region("Private House - Village Outskirts", world.player, world.multiworld)
    frados_house = Region("Frado's House", world.player, world.multiworld)
    feenus_house = Region("Feenu's House", world.player, world.multiworld)
    hut_in_kelaso = Region("Hut in Kelaso", world.player, world.multiworld)
    big_familys_house = Region("Big Family's House", world.player, world.multiworld)
    ancient_ruins__caverns = Region("Ancient Ruins - Caverns", world.player, world.multiworld)
    flying_fortress = Region("Flying Fortress", world.player, world.multiworld)
    missing_region = Region("Missing Region", world.player, world.multiworld)
    lot_wilderness__east = Region("Lot Wilderness - East", world.player, world.multiworld)
    lot_wilderness__west = Region("Lot Wilderness - West", world.player, world.multiworld)
    drill_machine__1f = Region("Drill Machine - 1F", world.player, world.multiworld)
    drill_machine__2f = Region("Drill Machine - 2F", world.player, world.multiworld)
    ancient_hospital_ruins__1f = Region("Ancient Hospital Ruins - 1F", world.player, world.multiworld)
    ancient_hospital_ruins__2f = Region("Ancient Hospital Ruins - 2F", world.player, world.multiworld)
    head_doctors_room = Region("Head Doctor's Room", world.player, world.multiworld)
    ancient_hospital_ruins__3f = Region("Ancient Hospital Ruins - 3F", world.player, world.multiworld)
    ancient_hospital_ruins__hall = Region("Ancient Hospital Ruins - Hall", world.player, world.multiworld)
    ancient_hospital_ruins__urn_room = Region("Ancient Hospital Ruins - Urn Room", world.player, world.multiworld)
    ancient_hospital_ruins__entrance = Region("Ancient Hospital Ruins - Entrance", world.player, world.multiworld)
    undersea_caverns = Region("Undersea Caverns", world.player, world.multiworld)
    forest_of_the_dead = Region("Forest of the Dead", world.player, world.multiworld)
    gul_mountains = Region("Gul Mountains", world.player, world.multiworld)
    mural_valley__west = Region("Mural Valley - West", world.player, world.multiworld)
    mural_valley__east = Region("Mural Valley - East", world.player, world.multiworld)
    road_to_jibral = Region("Road to Jibral", world.player, world.multiworld)
    flying_fortress__1f = Region("Flying Fortress - 1F", world.player, world.multiworld)
    flying_fortress__2f = Region("Flying Fortress - 2F", world.player, world.multiworld)
    laser_field = Region("Laser Field", world.player, world.multiworld)
    underground_river = Region("Underground River", world.player, world.multiworld)
    ancient_factory = Region("Ancient Factory", world.player, world.multiworld)
    wire_highlands = Region("Wire Highlands", world.player, world.multiworld)
    ancient_prison__moat = Region("Ancient Prison - Moat", world.player, world.multiworld)
    pachess_town__underground = Region("Pachess Town - Underground", world.player, world.multiworld)
    pachess_town__warehouse = Region("Pachess Town - Warehouse", world.player, world.multiworld)
    nenes_fortress__1f_hallway = Region("Nene's Fortress - 1F Hallway", world.player, world.multiworld)
    nenes_fortress__2f_hallway = Region("Nene's Fortress - 2F Hallway", world.player, world.multiworld)
    nenes_fortress__3f_hallway = Region("Nene's Fortress - 3F Hallway", world.player, world.multiworld)
    nenes_fortress__4f_hallway = Region("Nene's Fortress - 4F Hallway", world.player, world.multiworld)
    nenes_fortress__5f_hallway = Region("Nene's Fortress - 5F Hallway", world.player, world.multiworld)
    devour_forest = Region("Devour Forest", world.player, world.multiworld)
    ancient_ruins__forest = Region("Ancient Ruins - Forest", world.player, world.multiworld)
    sea_cube__level_1 = Region("Sea Cube - Level 1", world.player, world.multiworld)
    sea_cube__level_2 = Region("Sea Cube - Level 2", world.player, world.multiworld)
    sea_cube__level_3 = Region("Sea Cube - Level 3", world.player, world.multiworld)
    sea_cube__deepest_area = Region("Sea Cube - Deepest Area", world.player, world.multiworld)
    sea_cube__hall = Region("Sea Cube - Hall", world.player, world.multiworld)
    mecha_base__1f = Region("Mecha Base - 1F", world.player, world.multiworld)
    mecha_base__2f = Region("Mecha Base - 2F", world.player, world.multiworld)
    mecha_base__3f = Region("Mecha Base - 3F", world.player, world.multiworld)
    mecha_base__4f = Region("Mecha Base - 4F", world.player, world.multiworld)
    mecha_base__top_floor = Region("Mecha Base - Top Floor", world.player, world.multiworld)
    upper_mecha_base__1f = Region("Upper Mecha Base - 1F", world.player, world.multiworld)
    upper_mecha_base__2f = Region("Upper Mecha Base - 2F", world.player, world.multiworld)
    upper_mecha_base__3f = Region("Upper Mecha Base - 3F", world.player, world.multiworld)
    upper_mecha_base__4f = Region("Upper Mecha Base - 4F", world.player, world.multiworld)
    upper_mecha_base__top_floor = Region("Upper Mecha Base - Top Floor", world.player, world.multiworld)
    primitive_cube = Region("Primitive Cube", world.player, world.multiworld)
    primitive_cube__level_1 = Region("Primitive Cube - Level 1", world.player, world.multiworld)
    primitive_cube__level_2 = Region("Primitive Cube - Level 2", world.player, world.multiworld)
    primitive_cube__cauldron_chamber = Region("Primitive Cube - Cauldron Chamber", world.player, world.multiworld)
    aurora_ruins = Region("Aurora Ruins", world.player, world.multiworld)
    exile_forest__caverns = Region("Exile Forest - Caverns", world.player, world.multiworld)
    treasure_storehouse__1b = Region("Treasure Storehouse - 1B", world.player, world.multiworld)
    treasure_storehouse__2b = Region("Treasure Storehouse - 2B", world.player, world.multiworld)
    treasure_storehouse = Region("Treasure Storehouse", world.player, world.multiworld)

    regions = [
        talta_village,
        sheep_tribe_camp__wilderness,
        lago_village,
        sheep_tribe_camp__forest,
        mechat_crash_site,
        moire_village,
        talta_village_camp,
        jibral_castle,
        jibral_castle_town,
        jibral_castle_town__castle_gate,
        jibral_castle__basement_hallway,
        jibral_castle__inner_courtyard,
        alumaru_village,
        baroy_town,
        baroy_town__gate_room,
        baroy_town__temple_basement,
        paches_town,
        devour_village,
        noluta_village,
        kelaso_village,
        kelaso_village__underground,
        mecha_robo_cube,
        sheep_tribe_camp__lal_mountains,
        jibral_castle__1f_great_hall,
        tata_village,
        village_chiefs_house__basement,
        old_mans_house,
        plantlovers_house__1f,
        town_hall,
        marumaros_house__1f,
        private_house,
        shus_house,
        jiros_house__1f,
        jiros_house__2f,
        klukes_house__1f,
        inn,
        shady_room,
        house_by_the_fountain,
        bodyguards_office,
        vase_workshop,
        spell_and_accessory_shop,
        inn__1f,
        inn__2f,
        item_shop,
        cafe_jibral,
        kitchen,
        guest_quarters,
        blademasters_waiting_quarters,
        minister_of_states_hall,
        senior_ministers_hall,
        zolas_bathroom,
        kings_quarters,
        soldiers_waiting_quarters,
        eternal_engine_lab,
        lounge,
        surasuras_friends_house,
        scholars_house,
        waiting_room__1f,
        waiting_room__2f,
        house_near_temple,
        house_by_general_store,
        rebuilding_garage,
        maintenance_room,
        control_room,
        pacifists_house,
        mr_bederays_house,
        large_familys_house,
        inn__guest_room,
        elders_house__bedroom,
        old_ladys_house__1f,
        old_ladys_house__2f,
        private_house__village_outskirts,
        frados_house,
        feenus_house,
        hut_in_kelaso,
        big_familys_house,
        ancient_ruins__caverns,
        flying_fortress,
        missing_region,
        lot_wilderness__east,
        lot_wilderness__west,
        drill_machine__1f,
        drill_machine__2f,
        ancient_hospital_ruins__1f,
        ancient_hospital_ruins__2f,
        head_doctors_room,
        ancient_hospital_ruins__3f,
        ancient_hospital_ruins__hall,
        ancient_hospital_ruins__urn_room,
        ancient_hospital_ruins__entrance,
        undersea_caverns,
        forest_of_the_dead,
        gul_mountains,
        mural_valley__west,
        mural_valley__east,
        road_to_jibral,
        flying_fortress__1f,
        flying_fortress__2f,
        laser_field,
        underground_river,
        ancient_factory,
        wire_highlands,
        ancient_prison__moat,
        pachess_town__underground,
        pachess_town__warehouse,
        nenes_fortress__1f_hallway,
        nenes_fortress__2f_hallway,
        nenes_fortress__3f_hallway,
        nenes_fortress__4f_hallway,
        nenes_fortress__5f_hallway,
        devour_forest,
        ancient_ruins__forest,
        sea_cube__level_1,
        sea_cube__level_2,
        sea_cube__level_3,
        sea_cube__deepest_area,
        sea_cube__hall,
        mecha_base__1f,
        mecha_base__2f,
        mecha_base__3f,
        mecha_base__4f,
        mecha_base__top_floor,
        upper_mecha_base__1f,
        upper_mecha_base__2f,
        upper_mecha_base__3f,
        upper_mecha_base__4f,
        upper_mecha_base__top_floor,
        primitive_cube,
        primitive_cube__level_1,
        primitive_cube__level_2,
        primitive_cube__cauldron_chamber,
        aurora_ruins,
        exile_forest__caverns,
        treasure_storehouse__1b,
        treasure_storehouse__2b,
        treasure_storehouse,
    ]

    world.multiworld.regions += regions


def connect_regions(world: BlueDragonWorld) -> None:
    pass