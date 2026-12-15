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
    "map_av" : "Alumaru Village",
    "map_av_i_2f" : "Alumaru Village - Inn - 2F",
    "map_av_sh" : "Alumaru Village - Scholar's House",
    "map_av_sfh" : "Alumaru Village - Sura-Sura's Friend's House",
    "map_af" : "Ancient Factory",
    "map_ahr_1f" : "Ancient Hospital Ruins - 1F",
    "map_ahr_2f" : "Ancient Hospital Ruins - 2F",
    "map_ahr_3f" : "Ancient Hospital Ruins - 3F",
    "map_ahr_e" : "Ancient Hospital Ruins - Entrance",
    "map_ahr_h" : "Ancient Hospital Ruins - Hall",
    "map_ahr_ur" : "Ancient Hospital Ruins - Urn Room",
    "map_ap_m" : "Ancient Prison - Moat",
    "map_ar_c" : "Ancient Ruins - Caverns",
    "map_ar_f" : "Ancient Ruins - Forest",
    "map_ar" : "Aurora Ruins",
    "map_bt" : "Baroy Town",
    "map_bt_cr" : "Baroy Town - Control Room",
    "map_bt_gr" : "Baroy Town - Gate Room",
    "map_bt_hnt" : "Baroy Town - House Near Temple",
    "map_bt_hbgs" : "Baroy Town - House by General Store",
    "map_bt_i_2f" : "Baroy Town - Inn - 2F",
    "map_bt_mr" : "Baroy Town - Maintenance Room",
    "map_bt_rg" : "Baroy Town - Rebuilding Garage",
    "map_bt_tb" : "Baroy Town - Temple Basement",
    "map_bt_wr_1f" : "Baroy Town - Waiting Room - 1F",
    "map_bt_wr_2f" : "Baroy Town - Waiting Room - 2F",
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
    "map_df" : "Devour Forest",
    "map_dv" : "Devour Village",
    "map_dv_i" : "Devour Village - Inn",
    "map_dv_olh_1f" : "Devour Village - Old Lady's House - 1F",
    "map_dv_olh_2f" : "Devour Village - Old Lady's House - 2F",
    "map_dv_ph" : "Devour Village - Private House",
    "map_dv_ph_vo" : "Devour Village - Private House - Village Outskirts",
    "map_dm_1f" : "Drill Machine - 1F",
    "map_dm_2f" : "Drill Machine - 2F",
    "map_ef_c" : "Exile Forest - Caverns",
    "map_ff" : "Flying Fortress",
    "map_ff_1f" : "Flying Fortress - 1F",
    "map_ff_2f" : "Flying Fortress - 2F",
    "map_fotd" : "Forest of the Dead",
    "map_gm" : "Gul Mountains",
    "map_hdr" : "Head Doctor's Room",
    "map_jc_1fgh" : "Jibral Castle - 1F Great Hall",
    "map_jc_1fgh_bwq" : "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters",
    "map_jc_1fgh_eel" : "Jibral Castle - 1F Great Hall - Eternal Engine Lab",
    "map_jc_1fgh_gq" : "Jibral Castle - 1F Great Hall - Guest Quarters",
    "map_jc_1fgh_kq" : "Jibral Castle - 1F Great Hall - King's Quarters",
    "map_jc_1fgh_k" : "Jibral Castle - 1F Great Hall - Kitchen",
    "map_jc_1fgh_l" : "Jibral Castle - 1F Great Hall - Lounge",
    "map_jc_1fgh_mosh" : "Jibral Castle - 1F Great Hall - Minister of State's Hall",
    "map_jc_1fgh_smh" : "Jibral Castle - 1F Great Hall - Senior Minister's Hall",
    "map_jc_1fgh_swq" : "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters",
    "map_jc_1fgh_zq" : "Jibral Castle - 1F Great Hall - Zola's Quarters",
    "map_jc_bh" : "Jibral Castle - Basement Hallway",
    "map_jc_ic" : "Jibral Castle - Inner Courtyard",
    "map_jct" : "Jibral Castle Town",
    "map_jct_bt" : "Jibral Castle Town - Bell Tower",
    "map_jct_bt_bo" : "Jibral Castle Town - Bell Tower - Bodyguard's Office",
    "map_jct_bt_cj" : "Jibral Castle Town - Bell Tower - Cafe Jibral",
    "map_jct_bt_hbtf" : "Jibral Castle Town - Bell Tower - House by the Fountain",
    "map_jct_bt_i_1f" : "Jibral Castle Town - Bell Tower - Inn - 1F",
    "map_jct_bt_i_2f" : "Jibral Castle Town - Bell Tower - Inn - 2F",
    "map_jct_bt_is" : "Jibral Castle Town - Bell Tower - Item Shop",
    "map_jct_bt_sr" : "Jibral Castle Town - Bell Tower - Shady Room",
    "map_jct_bt_saas" : "Jibral Castle Town - Bell Tower - Spell and Accessory Shop",
    "map_jct_bt_vw" : "Jibral Castle Town - Bell Tower - Vase Workshop",
    "map_jct_cg" : "Jibral Castle Town - Castle Gate",
    "map_jct_i_2f" : "Jibral Castle Town - Inn - 2F",
    "map_kv" : "Kelaso Village",
    "map_kv_fh" : "Kelaso Village - Feenu's House",
    "map_kv_i" : "Kelaso Village - Inn",
    "map_kv_kl" : "Kelaso Village - Kelaso Lodge",
    "map_kv_u" : "Kelaso Village - Underground",
    "map_lv" : "Lago Village",
    "map_lv_mh_1f" : "Lago Village - Marumaro's House - 1F",
    "map_lv_omh" : "Lago Village - Old Man's House",
    "map_lv_ph_1f" : "Lago Village - Plant-Lover's House - 1F",
    "map_lv_th" : "Lago Village - Town Hall",
    "map_lv_vch_b" : "Lago Village - Village Chief's House - Basement",
    "map_lf" : "Laser Field",
    "map_lw_e" : "Lot Wilderness - East",
    "map_lw_w" : "Lot Wilderness - West",
    "map_mb_1f" : "Mecha Base - 1F",
    "map_mb_2f" : "Mecha Base - 2F",
    "map_mb_3f" : "Mecha Base - 3F",
    "map_mb_4f" : "Mecha Base - 4F",
    "map_mb_tf" : "Mecha Base - Top Floor",
    "map_mrc" : "Mecha Robo Cube",
    "map_mcs" : "Mechat Crash Site",
    "map_mt" : "Mural Town",
    "map_mv_e" : "Mural Valley - East",
    "map_mv_w" : "Mural Valley - West",
    "map_nf_1fh" : "Nene's Fortress - 1F Hallway",
    "map_nf_2fh" : "Nene's Fortress - 2F Hallway",
    "map_nf_3fh" : "Nene's Fortress - 3F Hallway",
    "map_nf_4fh" : "Nene's Fortress - 4F Hallway",
    "map_nf_5fh" : "Nene's Fortress - 5F Hallway",
    "map_nv" : "Noluta Village",
    "map_nv_fh" : "Noluta Village - Frado's House",
    "map_nv_i" : "Noluta Village - Inn",
    "map_nv_is" : "Noluta Village - Item Shop",
    "map_nv_omh" : "Noluta Village - Old Man's House",
    "map_nv_saas" : "Noluta Village - Spell and Accessory Shop",
    "map_pt" : "Pachess Town",
    "map_pt_bfh" : "Pachess Town - Big Family's House",
    "map_pt_eh" : "Pachess Town - Elder's House",
    "map_pt_i" : "Pachess Town - Inn",
    "map_pt_lfh" : "Pachess Town - Large Family's House",
    "map_pt_mbh" : "Pachess Town - Mr. Bederay's House",
    "map_pt_ph" : "Pachess Town - Pacifist's House",
    "map_pt_u" : "Pachess Town - Underground",
    "map_pc" : "Primitive Cube",
    "map_pc_cc" : "Primitive Cube - Cauldron Chamber",
    "map_pc_l1" : "Primitive Cube - Level 1",
    "map_pc_l2" : "Primitive Cube - Level 2",
    "map_rtj" : "Road to Jibral",
    "map_sc_da" : "Sea Cube - Deepest Area",
    "map_sc_h" : "Sea Cube - Hall",
    "map_sc_l1" : "Sea Cube - Level 1",
    "map_sc_l2" : "Sea Cube - Level 2",
    "map_sc_l3" : "Sea Cube - Level 3",
    "map_stc_f" : "Sheep Tribe Camp - Forest",
    "map_stc_lm" : "Sheep Tribe Camp - Lal Mountains",
    "map_stc_w" : "Sheep Tribe Camp - Wilderness",
    "map_tv" : "Talta Village",
    "map_tv_i" : "Talta Village - Inn",
    "map_tv_is" : "Talta Village - Item Shop",
    "map_tv_jh_1f" : "Talta Village - Jiro's House - 1F",
    "map_tv_jh_2f" : "Talta Village - Jiro's House - 2F",
    "map_tv_kh_1f" : "Talta Village - Kluke's House - 1F",
    "map_tv_ph" : "Talta Village - Private House",
    "map_tv_sh" : "Talta Village - Shu's House",
    "map_tvc" : "Talta Village Camp",
    "map_ts" : "Treasure Storehouse",
    "map_ts_1b" : "Treasure Storehouse - 1B",
    "map_ts_2b" : "Treasure Storehouse - 2B",
    "map_ur" : "Underground River",
    "map_uc" : "Undersea Caverns",
    "map_umb_1f" : "Upper Mecha Base - 1F",
    "map_umb_2f" : "Upper Mecha Base - 2F",
    "map_umb_3f" : "Upper Mecha Base - 3F",
    "map_umb_4f" : "Upper Mecha Base - 4F",
    "map_umb_tf" : "Upper Mecha Base - Top Floor",
    "warps" : "Warp Points",
    "map_wh" : "Wire Highlands",
    "map_wm" : "World Map",
}

def create_and_connect_regions(world: BlueDragonWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: BlueDragonWorld) -> None:
    regions: set[Region] = set()

    # Generated Regions
    if world.options.chestsanity == "true":
        regions.add(Region("Pachess Town - Pacifist's House", world.player, world.multiworld))
        regions.add(Region("Ancient Factory", world.player, world.multiworld))
        regions.add(Region("Mural Town", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - King's Quarters", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Large Family's House", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Inn", world.player, world.multiworld))
        regions.add(Region("Sheep Tribe Camp - Forest", world.player, world.multiworld))
        regions.add(Region("Talta Village - Item Shop", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Zola's Quarters", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Control Room", world.player, world.multiworld))
        regions.add(Region("Lago Village - Plant-Lover's House - 1F", world.player, world.multiworld))
        regions.add(Region("Talta Village - Private House", world.player, world.multiworld))
        regions.add(Region("Lago Village - Town Hall", world.player, world.multiworld))
        regions.add(Region("Baroy Town - House Near Temple", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Castle Gate", world.player, world.multiworld))
        regions.add(Region("World Map", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower", world.player, world.multiworld))
        regions.add(Region("Devour Village", world.player, world.multiworld))
        regions.add(Region("Treasure Storehouse - 1B", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Level 1", world.player, world.multiworld))
        regions.add(Region("Devour Village - Old Lady's House - 2F", world.player, world.multiworld))
        regions.add(Region("Baroy Town - House by General Store", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Cauldron Chamber", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Hall", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Rebuilding Garage", world.player, world.multiworld))
        regions.add(Region("Talta Village - Kluke's House - 1F", world.player, world.multiworld))
        regions.add(Region("Noluta Village - Spell and Accessory Shop", world.player, world.multiworld))
        regions.add(Region("Ancient Ruins - Caverns", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 4F", world.player, world.multiworld))
        regions.add(Region("Devour Village - Old Lady's House - 1F", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - 1F", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Inn - 2F", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 1F Hallway", world.player, world.multiworld))
        regions.add(Region("Lot Wilderness - West", world.player, world.multiworld))
        regions.add(Region("Primitive Cube", world.player, world.multiworld))
        regions.add(Region("Noluta Village - Item Shop", world.player, world.multiworld))
        regions.add(Region("Devour Village - Inn", world.player, world.multiworld))
        regions.add(Region("Mechat Crash Site", world.player, world.multiworld))
        regions.add(Region("Sheep Tribe Camp - Lal Mountains", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Cafe Jibral", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Vase Workshop", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Underground", world.player, world.multiworld))
        regions.add(Region("Talta Village - Inn", world.player, world.multiworld))
        regions.add(Region("Lago Village", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall", world.player, world.multiworld))
        regions.add(Region("Talta Village Camp", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 2F", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - Basement Hallway", world.player, world.multiworld))
        regions.add(Region("Drill Machine - 1F", world.player, world.multiworld))
        regions.add(Region("Drill Machine - 2F", world.player, world.multiworld))
        regions.add(Region("Ancient Prison - Moat", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Level 3", world.player, world.multiworld))
        regions.add(Region("Lago Village - Old Man's House", world.player, world.multiworld))
        regions.add(Region("Primitive Cube - Level 2", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - House by the Fountain", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Minister of State's Hall", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Gate Room", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Eternal Engine Lab", world.player, world.multiworld))
        regions.add(Region("Ancient Ruins - Forest", world.player, world.multiworld))
        regions.add(Region("Underground River", world.player, world.multiworld))
        regions.add(Region("Alumaru Village - Inn - 2F", world.player, world.multiworld))
        regions.add(Region("Treasure Storehouse", world.player, world.multiworld))
        regions.add(Region("Aurora Ruins", world.player, world.multiworld))
        regions.add(Region("Talta Village - Shu's House", world.player, world.multiworld))
        regions.add(Region("Noluta Village - Old Man's House", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 5F Hallway", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 2F", world.player, world.multiworld))
        regions.add(Region("Lago Village - Village Chief's House - Basement", world.player, world.multiworld))
        regions.add(Region("Kelaso Village", world.player, world.multiworld))
        regions.add(Region("Devour Forest", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Deepest Area", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 1F", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 4F", world.player, world.multiworld))
        regions.add(Region("Devour Village - Private House - Village Outskirts", world.player, world.multiworld))
        regions.add(Region("Talta Village", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Inn - 2F", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Guest Quarters", world.player, world.multiworld))
        regions.add(Region("Sheep Tribe Camp - Wilderness", world.player, world.multiworld))
        regions.add(Region("Flying Fortress", world.player, world.multiworld))
        regions.add(Region("Talta Village - Jiro's House - 2F", world.player, world.multiworld))
        regions.add(Region("Mecha Robo Cube", world.player, world.multiworld))
        regions.add(Region("Kelaso Village - Feenu's House", world.player, world.multiworld))
        regions.add(Region("Talta Village - Jiro's House - 1F", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Waiting Room - 1F", world.player, world.multiworld))
        regions.add(Region("Treasure Storehouse - 2B", world.player, world.multiworld))
        regions.add(Region("Road to Jibral", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - 2F", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Big Family's House", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 3F Hallway", world.player, world.multiworld))
        regions.add(Region("Mural Valley - East", world.player, world.multiworld))
        regions.add(Region("Alumaru Village - Scholar's House", world.player, world.multiworld))
        regions.add(Region("Laser Field", world.player, world.multiworld))
        regions.add(Region("Exile Forest - Caverns", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 4F Hallway", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Mr. Bederay's House", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 3F", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop", world.player, world.multiworld))
        regions.add(Region("Head Doctor's Room", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Item Shop", world.player, world.multiworld))
        regions.add(Region("Lot Wilderness - East", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - 1F", world.player, world.multiworld))
        regions.add(Region("Mecha Base - Top Floor", world.player, world.multiworld))
        regions.add(Region("Devour Village - Private House", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - Entrance", world.player, world.multiworld))
        regions.add(Region("Undersea Caverns", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Kitchen", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - Urn Room", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - 3F", world.player, world.multiworld))
        regions.add(Region("Gul Mountains", world.player, world.multiworld))
        regions.add(Region("Wire Highlands", world.player, world.multiworld))
        regions.add(Region("Mural Valley - West", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - Inner Courtyard", world.player, world.multiworld))
        regions.add(Region("Pachess Town", world.player, world.multiworld))
        regions.add(Region("Ancient Hospital Ruins - Hall", world.player, world.multiworld))
        regions.add(Region("Flying Fortress - 2F", world.player, world.multiworld))
        regions.add(Region("Mecha Base - 3F", world.player, world.multiworld))
        regions.add(Region("Alumaru Village", world.player, world.multiworld))
        regions.add(Region("Forest of the Dead", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Senior Minister's Hall", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Bodyguard's Office", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Inn - 2F", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Temple Basement", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Maintenance Room", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Level 2", world.player, world.multiworld))
        regions.add(Region("Pachess Town - Elder's House", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - 1F", world.player, world.multiworld))
        regions.add(Region("Upper Mecha Base - Top Floor", world.player, world.multiworld))
        regions.add(Region("Kelaso Village - Underground", world.player, world.multiworld))
        regions.add(Region("Jibral Castle - 1F Great Hall - Lounge", world.player, world.multiworld))
        regions.add(Region("Baroy Town", world.player, world.multiworld))
        regions.add(Region("Sea Cube - Level 1", world.player, world.multiworld))
        regions.add(Region("Nene's Fortress - 2F Hallway", world.player, world.multiworld))
        regions.add(Region("Kelaso Village - Kelaso Lodge", world.player, world.multiworld))
        regions.add(Region("Noluta Village - Inn", world.player, world.multiworld))
        regions.add(Region("Alumaru Village - Sura-Sura's Friend's House", world.player, world.multiworld))
        regions.add(Region("Noluta Village", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Shady Room", world.player, world.multiworld))
        regions.add(Region("Lago Village - Marumaro's House - 1F", world.player, world.multiworld))
        regions.add(Region("Baroy Town - Waiting Room - 2F", world.player, world.multiworld))
        regions.add(Region("Jibral Castle Town - Bell Tower - Inn - 1F", world.player, world.multiworld))
        regions.add(Region("Kelaso Village - Inn", world.player, world.multiworld))
        regions.add(Region("Noluta Village - Frado's House", world.player, world.multiworld))
    if world.options.warpsanity == "warp_points":
        regions.add(Region("Warp Points", world.player, world.multiworld))
    if world.options.warpsanity == "warp_keys":
        regions.add(Region("Warp Points", world.player, world.multiworld))
    if world.options.warpsanity == "warp_points_and_keys":
        regions.add(Region("Warp Points", world.player, world.multiworld))
    if world.options.skillsanity == "no_requirements_global":
        regions.add(Region("Class Black Magic", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic", world.player, world.multiworld))
        regions.add(Region("Class Sword Master", world.player, world.multiworld))
        regions.add(Region("Class Monk", world.player, world.multiworld))
        regions.add(Region("Class Support Magic", world.player, world.multiworld))
        regions.add(Region("Class White Magic", world.player, world.multiworld))
        regions.add(Region("Class Assassin", world.player, world.multiworld))
        regions.add(Region("Class Guardian", world.player, world.multiworld))
        regions.add(Region("Class Generalist", world.player, world.multiworld))
    if world.options.skillsanity == "requires_rank_global":
        regions.add(Region("Class Black Magic", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic", world.player, world.multiworld))
        regions.add(Region("Class Sword Master", world.player, world.multiworld))
        regions.add(Region("Class Monk", world.player, world.multiworld))
        regions.add(Region("Class Support Magic", world.player, world.multiworld))
        regions.add(Region("Class White Magic", world.player, world.multiworld))
        regions.add(Region("Class Assassin", world.player, world.multiworld))
        regions.add(Region("Class Guardian", world.player, world.multiworld))
        regions.add(Region("Class Generalist", world.player, world.multiworld))
    if world.options.skillsanity == "no_requirements_per_character":
        regions.add(Region("Class Assassin - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Zola", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Monk - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Jiro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Zola", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Shu", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Zola", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Shu", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Monk - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Monk - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Zola", world.player, world.multiworld))
    if world.options.skillsanity == "requires_rank_per_character":
        regions.add(Region("Class Assassin - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Zola", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Monk - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Jiro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Zola", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Shu", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Zola", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Zola", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Shu", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Zola", world.player, world.multiworld))
        regions.add(Region("Class Sword Master - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Assassin - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class Monk - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Shu", world.player, world.multiworld))
        regions.add(Region("Class Generalist - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Monk - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Guardian - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Monk - Kluke", world.player, world.multiworld))
        regions.add(Region("Class Barrier Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Black Magic - Marumaro", world.player, world.multiworld))
        regions.add(Region("Class White Magic - Shu", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Jiro", world.player, world.multiworld))
        regions.add(Region("Class Support Magic - Zola", world.player, world.multiworld))

    world.multiworld.regions += regions


def connect_regions(world: BlueDragonWorld) -> None:
    if world.options.chestsanity == "true":
        map_av = world.get_region("Alumaru Village")
        map_av_i_2f = world.get_region("Alumaru Village - Inn - 2F")
        map_av_sh = world.get_region("Alumaru Village - Scholar's House")
        map_av_sfh = world.get_region("Alumaru Village - Sura-Sura's Friend's House")
        map_af = world.get_region("Ancient Factory")
        map_ahr_1f = world.get_region("Ancient Hospital Ruins - 1F")
        map_ahr_2f = world.get_region("Ancient Hospital Ruins - 2F")
        map_ahr_3f = world.get_region("Ancient Hospital Ruins - 3F")
        map_ahr_e = world.get_region("Ancient Hospital Ruins - Entrance")
        map_ahr_h = world.get_region("Ancient Hospital Ruins - Hall")
        map_ahr_ur = world.get_region("Ancient Hospital Ruins - Urn Room")
        map_ap_m = world.get_region("Ancient Prison - Moat")
        map_ar_c = world.get_region("Ancient Ruins - Caverns")
        map_ar_f = world.get_region("Ancient Ruins - Forest")
        map_ar = world.get_region("Aurora Ruins")
        map_bt = world.get_region("Baroy Town")
        map_bt_cr = world.get_region("Baroy Town - Control Room")
        map_bt_gr = world.get_region("Baroy Town - Gate Room")
        map_bt_hnt = world.get_region("Baroy Town - House Near Temple")
        map_bt_hbgs = world.get_region("Baroy Town - House by General Store")
        map_bt_i_2f = world.get_region("Baroy Town - Inn - 2F")
        map_bt_mr = world.get_region("Baroy Town - Maintenance Room")
        map_bt_rg = world.get_region("Baroy Town - Rebuilding Garage")
        map_bt_tb = world.get_region("Baroy Town - Temple Basement")
        map_bt_wr_1f = world.get_region("Baroy Town - Waiting Room - 1F")
        map_bt_wr_2f = world.get_region("Baroy Town - Waiting Room - 2F")
        map_df = world.get_region("Devour Forest")
        map_dv = world.get_region("Devour Village")
        map_dv_i = world.get_region("Devour Village - Inn")
        map_dv_olh_1f = world.get_region("Devour Village - Old Lady's House - 1F")
        map_dv_olh_2f = world.get_region("Devour Village - Old Lady's House - 2F")
        map_dv_ph = world.get_region("Devour Village - Private House")
        map_dv_ph_vo = world.get_region("Devour Village - Private House - Village Outskirts")
        map_dm_1f = world.get_region("Drill Machine - 1F")
        map_dm_2f = world.get_region("Drill Machine - 2F")
        map_ef_c = world.get_region("Exile Forest - Caverns")
        map_ff = world.get_region("Flying Fortress")
        map_ff_1f = world.get_region("Flying Fortress - 1F")
        map_ff_2f = world.get_region("Flying Fortress - 2F")
        map_fotd = world.get_region("Forest of the Dead")
        map_gm = world.get_region("Gul Mountains")
        map_hdr = world.get_region("Head Doctor's Room")
        map_jc_1fgh = world.get_region("Jibral Castle - 1F Great Hall")
        map_jc_1fgh_bwq = world.get_region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters")
        map_jc_1fgh_eel = world.get_region("Jibral Castle - 1F Great Hall - Eternal Engine Lab")
        map_jc_1fgh_gq = world.get_region("Jibral Castle - 1F Great Hall - Guest Quarters")
        map_jc_1fgh_kq = world.get_region("Jibral Castle - 1F Great Hall - King's Quarters")
        map_jc_1fgh_k = world.get_region("Jibral Castle - 1F Great Hall - Kitchen")
        map_jc_1fgh_l = world.get_region("Jibral Castle - 1F Great Hall - Lounge")
        map_jc_1fgh_mosh = world.get_region("Jibral Castle - 1F Great Hall - Minister of State's Hall")
        map_jc_1fgh_smh = world.get_region("Jibral Castle - 1F Great Hall - Senior Minister's Hall")
        map_jc_1fgh_swq = world.get_region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters")
        map_jc_1fgh_zq = world.get_region("Jibral Castle - 1F Great Hall - Zola's Quarters")
        map_jc_bh = world.get_region("Jibral Castle - Basement Hallway")
        map_jc_ic = world.get_region("Jibral Castle - Inner Courtyard")
        map_jct = world.get_region("Jibral Castle Town")
        map_jct_bt = world.get_region("Jibral Castle Town - Bell Tower")
        map_jct_bt_bo = world.get_region("Jibral Castle Town - Bell Tower - Bodyguard's Office")
        map_jct_bt_cj = world.get_region("Jibral Castle Town - Bell Tower - Cafe Jibral")
        map_jct_bt_hbtf = world.get_region("Jibral Castle Town - Bell Tower - House by the Fountain")
        map_jct_bt_i_1f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 1F")
        map_jct_bt_i_2f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 2F")
        map_jct_bt_is = world.get_region("Jibral Castle Town - Bell Tower - Item Shop")
        map_jct_bt_sr = world.get_region("Jibral Castle Town - Bell Tower - Shady Room")
        map_jct_bt_saas = world.get_region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop")
        map_jct_bt_vw = world.get_region("Jibral Castle Town - Bell Tower - Vase Workshop")
        map_jct_cg = world.get_region("Jibral Castle Town - Castle Gate")
        map_jct_i_2f = world.get_region("Jibral Castle Town - Inn - 2F")
        map_kv = world.get_region("Kelaso Village")
        map_kv_fh = world.get_region("Kelaso Village - Feenu's House")
        map_kv_i = world.get_region("Kelaso Village - Inn")
        map_kv_kl = world.get_region("Kelaso Village - Kelaso Lodge")
        map_kv_u = world.get_region("Kelaso Village - Underground")
        map_lv = world.get_region("Lago Village")
        map_lv_mh_1f = world.get_region("Lago Village - Marumaro's House - 1F")
        map_lv_omh = world.get_region("Lago Village - Old Man's House")
        map_lv_ph_1f = world.get_region("Lago Village - Plant-Lover's House - 1F")
        map_lv_th = world.get_region("Lago Village - Town Hall")
        map_lv_vch_b = world.get_region("Lago Village - Village Chief's House - Basement")
        map_lf = world.get_region("Laser Field")
        map_lw_e = world.get_region("Lot Wilderness - East")
        map_lw_w = world.get_region("Lot Wilderness - West")
        map_mb_1f = world.get_region("Mecha Base - 1F")
        map_mb_2f = world.get_region("Mecha Base - 2F")
        map_mb_3f = world.get_region("Mecha Base - 3F")
        map_mb_4f = world.get_region("Mecha Base - 4F")
        map_mb_tf = world.get_region("Mecha Base - Top Floor")
        map_mrc = world.get_region("Mecha Robo Cube")
        map_mcs = world.get_region("Mechat Crash Site")
        map_mt = world.get_region("Mural Town")
        map_mv_e = world.get_region("Mural Valley - East")
        map_mv_w = world.get_region("Mural Valley - West")
        map_nf_1fh = world.get_region("Nene's Fortress - 1F Hallway")
        map_nf_2fh = world.get_region("Nene's Fortress - 2F Hallway")
        map_nf_3fh = world.get_region("Nene's Fortress - 3F Hallway")
        map_nf_4fh = world.get_region("Nene's Fortress - 4F Hallway")
        map_nf_5fh = world.get_region("Nene's Fortress - 5F Hallway")
        map_nv = world.get_region("Noluta Village")
        map_nv_fh = world.get_region("Noluta Village - Frado's House")
        map_nv_i = world.get_region("Noluta Village - Inn")
        map_nv_is = world.get_region("Noluta Village - Item Shop")
        map_nv_omh = world.get_region("Noluta Village - Old Man's House")
        map_nv_saas = world.get_region("Noluta Village - Spell and Accessory Shop")
        map_pt = world.get_region("Pachess Town")
        map_pt_bfh = world.get_region("Pachess Town - Big Family's House")
        map_pt_eh = world.get_region("Pachess Town - Elder's House")
        map_pt_i = world.get_region("Pachess Town - Inn")
        map_pt_lfh = world.get_region("Pachess Town - Large Family's House")
        map_pt_mbh = world.get_region("Pachess Town - Mr. Bederay's House")
        map_pt_ph = world.get_region("Pachess Town - Pacifist's House")
        map_pt_u = world.get_region("Pachess Town - Underground")
        map_pc = world.get_region("Primitive Cube")
        map_pc_cc = world.get_region("Primitive Cube - Cauldron Chamber")
        map_pc_l1 = world.get_region("Primitive Cube - Level 1")
        map_pc_l2 = world.get_region("Primitive Cube - Level 2")
        map_rtj = world.get_region("Road to Jibral")
        map_sc_da = world.get_region("Sea Cube - Deepest Area")
        map_sc_h = world.get_region("Sea Cube - Hall")
        map_sc_l1 = world.get_region("Sea Cube - Level 1")
        map_sc_l2 = world.get_region("Sea Cube - Level 2")
        map_sc_l3 = world.get_region("Sea Cube - Level 3")
        map_stc_f = world.get_region("Sheep Tribe Camp - Forest")
        map_stc_lm = world.get_region("Sheep Tribe Camp - Lal Mountains")
        map_stc_w = world.get_region("Sheep Tribe Camp - Wilderness")
        map_tv = world.get_region("Talta Village")
        map_tv_i = world.get_region("Talta Village - Inn")
        map_tv_is = world.get_region("Talta Village - Item Shop")
        map_tv_jh_1f = world.get_region("Talta Village - Jiro's House - 1F")
        map_tv_jh_2f = world.get_region("Talta Village - Jiro's House - 2F")
        map_tv_kh_1f = world.get_region("Talta Village - Kluke's House - 1F")
        map_tv_ph = world.get_region("Talta Village - Private House")
        map_tv_sh = world.get_region("Talta Village - Shu's House")
        map_tvc = world.get_region("Talta Village Camp")
        map_ts = world.get_region("Treasure Storehouse")
        map_ts_1b = world.get_region("Treasure Storehouse - 1B")
        map_ts_2b = world.get_region("Treasure Storehouse - 2B")
        map_ur = world.get_region("Underground River")
        map_uc = world.get_region("Undersea Caverns")
        map_umb_1f = world.get_region("Upper Mecha Base - 1F")
        map_umb_2f = world.get_region("Upper Mecha Base - 2F")
        map_umb_3f = world.get_region("Upper Mecha Base - 3F")
        map_umb_4f = world.get_region("Upper Mecha Base - 4F")
        map_umb_tf = world.get_region("Upper Mecha Base - Top Floor")
        map_wh = world.get_region("Wire Highlands")
        map_wm = world.get_region("World Map")

    # Pachess Town - Pacifist's House
    # Ancient Factory
    # Mural Town
    # Jibral Castle - 1F Great Hall - King's Quarters
    # Pachess Town - Large Family's House
    # Pachess Town - Inn
    # Sheep Tribe Camp - Forest
    # Talta Village - Item Shop
    # Jibral Castle - 1F Great Hall - Zola's Quarters
    # Baroy Town - Control Room
    # Lago Village - Plant-Lover's House - 1F
    # Talta Village - Private House
    # Lago Village - Town Hall
    # Baroy Town - House Near Temple
    # Jibral Castle Town - Castle Gate
    # World Map
    # Jibral Castle Town - Bell Tower
    # Devour Village
    # Treasure Storehouse - 1B
    # Primitive Cube - Level 1
    # Devour Village - Old Lady's House - 2F
    # Baroy Town - House by General Store
    # Primitive Cube - Cauldron Chamber
    # Sea Cube - Hall
    # Baroy Town - Rebuilding Garage
    # Talta Village - Kluke's House - 1F
    # Noluta Village - Spell and Accessory Shop
    # Ancient Ruins - Caverns
    # Mecha Base - 4F
    # Devour Village - Old Lady's House - 1F
    # Ancient Hospital Ruins - 1F
    # Jibral Castle Town - Bell Tower - Inn - 2F
    # Nene's Fortress - 1F Hallway
    # Lot Wilderness - West
    # Primitive Cube
    # Noluta Village - Item Shop
    # Devour Village - Inn
    # Mechat Crash Site
    # Sheep Tribe Camp - Lal Mountains
    # Jibral Castle Town - Bell Tower - Cafe Jibral
    # Jibral Castle Town - Bell Tower - Vase Workshop
    # Pachess Town - Underground
    # Talta Village - Inn
    # Lago Village
    # Jibral Castle - 1F Great Hall
    # Talta Village Camp
    # Mecha Base - 2F
    # Jibral Castle - Basement Hallway
    # Drill Machine - 1F
    # Drill Machine - 2F
    # Ancient Prison - Moat
    # Sea Cube - Level 3
    # Lago Village - Old Man's House
    # Primitive Cube - Level 2
    # Jibral Castle Town - Bell Tower - House by the Fountain
    # Jibral Castle - 1F Great Hall - Minister of State's Hall
    # Baroy Town - Gate Room
    # Jibral Castle - 1F Great Hall - Eternal Engine Lab
    # Ancient Ruins - Forest
    # Underground River
    # Alumaru Village - Inn - 2F
    # Treasure Storehouse
    # Aurora Ruins
    # Talta Village - Shu's House
    # Noluta Village - Old Man's House
    # Nene's Fortress - 5F Hallway
    # Upper Mecha Base - 2F
    # Lago Village - Village Chief's House - Basement
    # Kelaso Village
    # Devour Forest
    # Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters
    # Sea Cube - Deepest Area
    # Mecha Base - 1F
    # Upper Mecha Base - 4F
    # Devour Village - Private House - Village Outskirts
    # Talta Village
    # Baroy Town - Inn - 2F
    # Jibral Castle - 1F Great Hall - Guest Quarters
    # Sheep Tribe Camp - Wilderness
    # Flying Fortress
    # Talta Village - Jiro's House - 2F
    # Mecha Robo Cube
    # Kelaso Village - Feenu's House
    # Talta Village - Jiro's House - 1F
    # Baroy Town - Waiting Room - 1F
    # Treasure Storehouse - 2B
    # Road to Jibral
    # Ancient Hospital Ruins - 2F
    # Jibral Castle Town
    # Pachess Town - Big Family's House
    # Nene's Fortress - 3F Hallway
    # Mural Valley - East
    # Alumaru Village - Scholar's House
    # Laser Field
    # Exile Forest - Caverns
    # Nene's Fortress - 4F Hallway
    # Pachess Town - Mr. Bederay's House
    # Upper Mecha Base - 3F
    # Jibral Castle Town - Bell Tower - Spell and Accessory Shop
    # Head Doctor's Room
    # Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters
    # Jibral Castle Town - Bell Tower - Item Shop
    # Lot Wilderness - East
    # Flying Fortress - 1F
    # Mecha Base - Top Floor
    # Devour Village - Private House
    # Ancient Hospital Ruins - Entrance
    # Undersea Caverns
    # Jibral Castle - 1F Great Hall - Kitchen
    # Ancient Hospital Ruins - Urn Room
    # Ancient Hospital Ruins - 3F
    # Gul Mountains
    # Wire Highlands
    # Mural Valley - West
    # Jibral Castle - Inner Courtyard
    # Pachess Town
    # Ancient Hospital Ruins - Hall
    # Flying Fortress - 2F
    # Mecha Base - 3F
    # Alumaru Village
    # Forest of the Dead
    # Jibral Castle - 1F Great Hall - Senior Minister's Hall
    # Jibral Castle Town - Bell Tower - Bodyguard's Office
    # Jibral Castle Town - Inn - 2F
    # Baroy Town - Temple Basement
    # Baroy Town - Maintenance Room
    # Sea Cube - Level 2
    # Pachess Town - Elder's House
    # Upper Mecha Base - 1F
    # Upper Mecha Base - Top Floor
    # Kelaso Village - Underground
    # Jibral Castle - 1F Great Hall - Lounge
    # Baroy Town
    # Sea Cube - Level 1
    # Nene's Fortress - 2F Hallway
    # Kelaso Village - Kelaso Lodge
    # Noluta Village - Inn
    # Alumaru Village - Sura-Sura's Friend's House
    # Noluta Village
    # Jibral Castle Town - Bell Tower - Shady Room
    # Lago Village - Marumaro's House - 1F
    # Baroy Town - Waiting Room - 2F
    # Jibral Castle Town - Bell Tower - Inn - 1F
    # Kelaso Village - Inn
    # Noluta Village - Frado's House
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

    # Class Black Magic
    # Class Barrier Magic
    # Class Sword Master
    # Class Monk
    # Class Support Magic
    # Class White Magic
    # Class Assassin
    # Class Guardian
    # Class Generalist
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

    # Class Black Magic
    # Class Barrier Magic
    # Class Sword Master
    # Class Monk
    # Class Support Magic
    # Class White Magic
    # Class Assassin
    # Class Guardian
    # Class Generalist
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

    # Class Assassin - Jiro
    # Class Assassin - Kluke
    # Class Assassin - Zola
    # Class Support Magic - Kluke
    # Class Monk - Zola
    # Class White Magic - Marumaro
    # Class Guardian - Jiro
    # Class White Magic - Kluke
    # Class Guardian - Zola
    # Class Assassin - Marumaro
    # Class Black Magic - Zola
    # Class Sword Master - Jiro
    # Class Generalist - Jiro
    # Class Sword Master - Shu
    # Class Barrier Magic - Kluke
    # Class Support Magic - Shu
    # Class Sword Master - Zola
    # Class White Magic - Zola
    # Class Generalist - Zola
    # Class Support Magic - Marumaro
    # Class Black Magic - Shu
    # Class Sword Master - Kluke
    # Class Barrier Magic - Jiro
    # Class Guardian - Shu
    # Class Black Magic - Jiro
    # Class Monk - Marumaro
    # Class Barrier Magic - Zola
    # Class Sword Master - Marumaro
    # Class White Magic - Jiro
    # Class Barrier Magic - Marumaro
    # Class Guardian - Marumaro
    # Class Assassin - Shu
    # Class Generalist - Marumaro
    # Class Monk - Shu
    # Class Generalist - Shu
    # Class Generalist - Kluke
    # Class Monk - Jiro
    # Class Guardian - Kluke
    # Class Black Magic - Kluke
    # Class Monk - Kluke
    # Class Barrier Magic - Shu
    # Class Black Magic - Marumaro
    # Class White Magic - Shu
    # Class Support Magic - Jiro
    # Class Support Magic - Zola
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

    # Class Assassin - Jiro
    # Class Assassin - Kluke
    # Class Assassin - Zola
    # Class Support Magic - Kluke
    # Class Monk - Zola
    # Class White Magic - Marumaro
    # Class Guardian - Jiro
    # Class White Magic - Kluke
    # Class Guardian - Zola
    # Class Assassin - Marumaro
    # Class Black Magic - Zola
    # Class Sword Master - Jiro
    # Class Generalist - Jiro
    # Class Sword Master - Shu
    # Class Barrier Magic - Kluke
    # Class Support Magic - Shu
    # Class Sword Master - Zola
    # Class White Magic - Zola
    # Class Generalist - Zola
    # Class Support Magic - Marumaro
    # Class Black Magic - Shu
    # Class Sword Master - Kluke
    # Class Barrier Magic - Jiro
    # Class Guardian - Shu
    # Class Black Magic - Jiro
    # Class Monk - Marumaro
    # Class Barrier Magic - Zola
    # Class Sword Master - Marumaro
    # Class White Magic - Jiro
    # Class Barrier Magic - Marumaro
    # Class Guardian - Marumaro
    # Class Assassin - Shu
    # Class Generalist - Marumaro
    # Class Monk - Shu
    # Class Generalist - Shu
    # Class Generalist - Kluke
    # Class Monk - Jiro
    # Class Guardian - Kluke
    # Class Black Magic - Kluke
    # Class Monk - Kluke
    # Class Barrier Magic - Shu
    # Class Black Magic - Marumaro
    # Class White Magic - Shu
    # Class Support Magic - Jiro
    # Class Support Magic - Zola
