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
    "tv" : "Talta Village",
    "stc_w" : "Sheep Tribe Camp - Wilderness",
    "lv" : "Lago Village",
    "stc_f" : "Sheep Tribe Camp - Forest",
    "mcs" : "Mechat Crash Site",
    "mt" : "Mural Town",
    "tvc" : "Talta Village Camp",
    "jct_bt" : "Jibral Castle Town - Bell Tower",
    "jct" : "Jibral Castle Town",
    "jct_cg" : "Jibral Castle Town - Castle Gate",
    "jc_bh" : "Jibral Castle - Basement Hallway",
    "jc_ic" : "Jibral Castle - Inner Courtyard",
    "av" : "Alumaru Village",
    "bt" : "Baroy Town",
    "bt_gr" : "Baroy Town - Gate Room",
    "bt_tb" : "Baroy Town - Temple Basement",
    "pt" : "Pachess Town",
    "dv" : "Devour Village",
    "nv" : "Noluta Village",
    "kv" : "Kelaso Village",
    "kv_u" : "Kelaso Village - Underground",
    "mrc" : "Mecha Robo Cube",
    "stc_lm" : "Sheep Tribe Camp - Lal Mountains",
    "jc_1fgh" : "Jibral Castle - 1F Great Hall",
    "lv_vch_b" : "Lago Village - Village Chief's House - Basement",
    "lv_omh" : "Lago Village - Old Man's House",
    "lv_ph_1f" : "Lago Village - Plant-Lover's House - 1F",
    "lv_th" : "Lago Village - Town Hall",
    "lv_mh_1f" : "Lago Village - Marumaro's House - 1F",
    "tv_ph" : "Talta Village - Private House",
    "tv_sh" : "Talta Village - Shu's House",
    "tv_jh_1f" : "Talta Village - Jiro's House - 1F",
    "tv_jh_2f" : "Talta Village - Jiro's House - 2F",
    "tv_kh_1f" : "Talta Village - Kluke's House - 1F",
    "tv_is" : "Talta Village - Item Shop",
    "jct_bt_sr" : "Jibral Castle Town - Bell Tower - Shady Room",
    "jct_bt_hbtf" : "Jibral Castle Town - Bell Tower - House by the Fountain",
    "jct_bt_bo" : "Jibral Castle Town - Bell Tower - Bodyguard's Office",
    "jct_bt_vw" : "Jibral Castle Town - Bell Tower - Vase Workshop",
    "jct_bt_saas" : "Jibral Castle Town - Bell Tower - Spell and Accessory Shop",
    "jct_bt_i_1f" : "Jibral Castle Town - Bell Tower - Inn - 1F",
    "jct_bt_i_2f" : "Jibral Castle Town - Bell Tower - Inn - 2F",
    "jct_bt_is" : "Jibral Castle Town - Bell Tower - Item Shop",
    "jct_bt_cj" : "Jibral Castle Town - Bell Tower - Cafe Jibral",
    "jc_1fgh_k" : "Jibral Castle - 1F Great Hall - Kitchen",
    "jc_1fgh_gq" : "Jibral Castle - 1F Great Hall - Guest Quarters",
    "jc_1fgh_bwq" : "Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters",
    "jc_1fgh_mosh" : "Jibral Castle - 1F Great Hall - Minister of State's Hall",
    "jc_1fgh_smh" : "Jibral Castle - 1F Great Hall - Senior Minister's Hall",
    "jc_1fgh_zq" : "Jibral Castle - 1F Great Hall - Zola's Quarters",
    "jc_1fgh_kq" : "Jibral Castle - 1F Great Hall - King's Quarters",
    "jc_1fgh_swq" : "Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters",
    "jc_1fgh_eel" : "Jibral Castle - 1F Great Hall - Eternal Engine Lab",
    "jc_1fgh_l" : "Jibral Castle - 1F Great Hall - Lounge",
    "av_sfh" : "Alumaru Village - Sura-Sura's Friend's House",
    "av_sh" : "Alumaru Village - Scholar's House",
    "av_i_2f" : "Alumaru Village - Inn - 2F",
    "bt_wr_1f" : "Baroy Town - Waiting Room - 1F",
    "bt_wr_2f" : "Baroy Town - Waiting Room - 2F",
    "bt_hnt" : "Baroy Town - House Near Temple",
    "bt_hbgs" : "Baroy Town - House by General Store",
    "bt_rg" : "Baroy Town - Rebuilding Garage",
    "bt_i_2f" : "Baroy Town - Inn - 2F",
    "bt_mr" : "Baroy Town - Maintenance Room",
    "bt_cr" : "Baroy Town - Control Room",
    "pt_ph" : "Pachess Town - Pacifist's House",
    "pt_mbh" : "Pachess Town - Mr. Bederay's House",
    "pt_lfh" : "Pachess Town - Large Family's House",
    "pt_i" : "Pachess Town - Inn",
    "pt_eh" : "Pachess Town - Elder's House",
    "dv_olh_1f" : "Devour Village - Old Lady's House - 1F",
    "dv_olh_2f" : "Devour Village - Old Lady's House - 2F",
    "dv_i" : "Devour Village - Inn",
    "dv_ph" : "Devour Village - Private House",
    "dv_ph_vo" : "Devour Village - Private House - Village Outskirts",
    "nv_omh" : "Noluta Village - Old Man's House",
    "nv_fh" : "Noluta Village - Frado's House",
    "nv_i" : "Noluta Village - Inn",
    "kv_fh" : "Kelaso Village - Feenu's House",
    "kv_i" : "Kelaso Village - Inn",
    "kv_kl" : "Kelaso Village - Kelaso Lodge",
    "nv_is" : "Noluta Village - Item Shop",
    "nv_saas" : "Noluta Village - Spell and Accessory Shop",
    "pt_bfh" : "Pachess Town - Big Family's House",
    "tv_i" : "Talta Village - Inn",
    "jct_i_2f" : "Jibral Castle Town - Inn - 2F",
    "ar_c" : "Ancient Ruins - Caverns",
    "ff" : "Flying Fortress",
    "lw_e" : "Lot Wilderness - East",
    "lw_w" : "Lot Wilderness - West",
    "dm_1f" : "Drill Machine - 1F",
    "dm_2f" : "Drill Machine - 2F",
    "ahr_1f" : "Ancient Hospital Ruins - 1F",
    "ahr_2f" : "Ancient Hospital Ruins - 2F",
    "hdr" : "Head Doctor's Room",
    "ahr_3f" : "Ancient Hospital Ruins - 3F",
    "ahr_h" : "Ancient Hospital Ruins - Hall",
    "ahr_ur" : "Ancient Hospital Ruins - Urn Room",
    "ahr_e" : "Ancient Hospital Ruins - Entrance",
    "uc" : "Undersea Caverns",
    "fotd" : "Forest of the Dead",
    "gm" : "Gul Mountains",
    "mv_w" : "Mural Valley - West",
    "mv_e" : "Mural Valley - East",
    "rtj" : "Road to Jibral",
    "ff_1f" : "Flying Fortress - 1F",
    "ff_2f" : "Flying Fortress - 2F",
    "lf" : "Laser Field",
    "ur" : "Underground River",
    "af" : "Ancient Factory",
    "wh" : "Wire Highlands",
    "ap_m" : "Ancient Prison - Moat",
    "pt_u" : "Pachess Town - Underground",
    "nf_1fh" : "Nene's Fortress - 1F Hallway",
    "nf_2fh" : "Nene's Fortress - 2F Hallway",
    "nf_3fh" : "Nene's Fortress - 3F Hallway",
    "nf_4fh" : "Nene's Fortress - 4F Hallway",
    "nf_5fh" : "Nene's Fortress - 5F Hallway",
    "df" : "Devour Forest",
    "ar_f" : "Ancient Ruins - Forest",
    "sc_l1" : "Sea Cube - Level 1",
    "sc_l2" : "Sea Cube - Level 2",
    "sc_l3" : "Sea Cube - Level 3",
    "sc_da" : "Sea Cube - Deepest Area",
    "sc_h" : "Sea Cube - Hall",
    "mb_1f" : "Mecha Base - 1F",
    "mb_2f" : "Mecha Base - 2F",
    "mb_3f" : "Mecha Base - 3F",
    "mb_4f" : "Mecha Base - 4F",
    "mb_tf" : "Mecha Base - Top Floor",
    "umb_1f" : "Upper Mecha Base - 1F",
    "umb_2f" : "Upper Mecha Base - 2F",
    "umb_3f" : "Upper Mecha Base - 3F",
    "umb_4f" : "Upper Mecha Base - 4F",
    "umb_tf" : "Upper Mecha Base - Top Floor",
    "pc" : "Primitive Cube",
    "pc_l1" : "Primitive Cube - Level 1",
    "pc_l2" : "Primitive Cube - Level 2",
    "pc_cc" : "Primitive Cube - Cauldron Chamber",
    "ar" : "Aurora Ruins",
    "ef_c" : "Exile Forest - Caverns",
    "ts_1b" : "Treasure Storehouse - 1B",
    "ts_2b" : "Treasure Storehouse - 2B",
    "ts" : "Treasure Storehouse",
    "wm" : "World Map",
}

def create_and_connect_regions(world: BlueDragonWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: BlueDragonWorld) -> None:
    tv = Region("Talta Village", world.player, world.multiworld)
    stc_w = Region("Sheep Tribe Camp - Wilderness", world.player, world.multiworld)
    lv = Region("Lago Village", world.player, world.multiworld)
    stc_f = Region("Sheep Tribe Camp - Forest", world.player, world.multiworld)
    mcs = Region("Mechat Crash Site", world.player, world.multiworld)
    mt = Region("Mural Town", world.player, world.multiworld)
    tvc = Region("Talta Village Camp", world.player, world.multiworld)
    jct_bt = Region("Jibral Castle Town - Bell Tower", world.player, world.multiworld)
    jct = Region("Jibral Castle Town", world.player, world.multiworld)
    jct_cg = Region("Jibral Castle Town - Castle Gate", world.player, world.multiworld)
    jc_bh = Region("Jibral Castle - Basement Hallway", world.player, world.multiworld)
    jc_ic = Region("Jibral Castle - Inner Courtyard", world.player, world.multiworld)
    av = Region("Alumaru Village", world.player, world.multiworld)
    bt = Region("Baroy Town", world.player, world.multiworld)
    bt_gr = Region("Baroy Town - Gate Room", world.player, world.multiworld)
    bt_tb = Region("Baroy Town - Temple Basement", world.player, world.multiworld)
    pt = Region("Pachess Town", world.player, world.multiworld)
    dv = Region("Devour Village", world.player, world.multiworld)
    nv = Region("Noluta Village", world.player, world.multiworld)
    kv = Region("Kelaso Village", world.player, world.multiworld)
    kv_u = Region("Kelaso Village - Underground", world.player, world.multiworld)
    mrc = Region("Mecha Robo Cube", world.player, world.multiworld)
    stc_lm = Region("Sheep Tribe Camp - Lal Mountains", world.player, world.multiworld)
    jc_1fgh = Region("Jibral Castle - 1F Great Hall", world.player, world.multiworld)
    lv_vch_b = Region("Lago Village - Village Chief's House - Basement", world.player, world.multiworld)
    lv_omh = Region("Lago Village - Old Man's House", world.player, world.multiworld)
    lv_ph_1f = Region("Lago Village - Plant-Lover's House - 1F", world.player, world.multiworld)
    lv_th = Region("Lago Village - Town Hall", world.player, world.multiworld)
    lv_mh_1f = Region("Lago Village - Marumaro's House - 1F", world.player, world.multiworld)
    tv_ph = Region("Talta Village - Private House", world.player, world.multiworld)
    tv_sh = Region("Talta Village - Shu's House", world.player, world.multiworld)
    tv_jh_1f = Region("Talta Village - Jiro's House - 1F", world.player, world.multiworld)
    tv_jh_2f = Region("Talta Village - Jiro's House - 2F", world.player, world.multiworld)
    tv_kh_1f = Region("Talta Village - Kluke's House - 1F", world.player, world.multiworld)
    tv_is = Region("Talta Village - Item Shop", world.player, world.multiworld)
    jct_bt_sr = Region("Jibral Castle Town - Bell Tower - Shady Room", world.player, world.multiworld)
    jct_bt_hbtf = Region("Jibral Castle Town - Bell Tower - House by the Fountain", world.player, world.multiworld)
    jct_bt_bo = Region("Jibral Castle Town - Bell Tower - Bodyguard's Office", world.player, world.multiworld)
    jct_bt_vw = Region("Jibral Castle Town - Bell Tower - Vase Workshop", world.player, world.multiworld)
    jct_bt_saas = Region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop", world.player, world.multiworld)
    jct_bt_i_1f = Region("Jibral Castle Town - Bell Tower - Inn - 1F", world.player, world.multiworld)
    jct_bt_i_2f = Region("Jibral Castle Town - Bell Tower - Inn - 2F", world.player, world.multiworld)
    jct_bt_is = Region("Jibral Castle Town - Bell Tower - Item Shop", world.player, world.multiworld)
    jct_bt_cj = Region("Jibral Castle Town - Bell Tower - Cafe Jibral", world.player, world.multiworld)
    jc_1fgh_k = Region("Jibral Castle - 1F Great Hall - Kitchen", world.player, world.multiworld)
    jc_1fgh_gq = Region("Jibral Castle - 1F Great Hall - Guest Quarters", world.player, world.multiworld)
    jc_1fgh_bwq = Region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters", world.player, world.multiworld)
    jc_1fgh_mosh = Region("Jibral Castle - 1F Great Hall - Minister of State's Hall", world.player, world.multiworld)
    jc_1fgh_smh = Region("Jibral Castle - 1F Great Hall - Senior Minister's Hall", world.player, world.multiworld)
    jc_1fgh_zq = Region("Jibral Castle - 1F Great Hall - Zola's Quarters", world.player, world.multiworld)
    jc_1fgh_kq = Region("Jibral Castle - 1F Great Hall - King's Quarters", world.player, world.multiworld)
    jc_1fgh_swq = Region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters", world.player, world.multiworld)
    jc_1fgh_eel = Region("Jibral Castle - 1F Great Hall - Eternal Engine Lab", world.player, world.multiworld)
    jc_1fgh_l = Region("Jibral Castle - 1F Great Hall - Lounge", world.player, world.multiworld)
    av_sfh = Region("Alumaru Village - Sura-Sura's Friend's House", world.player, world.multiworld)
    av_sh = Region("Alumaru Village - Scholar's House", world.player, world.multiworld)
    av_i_2f = Region("Alumaru Village - Inn - 2F", world.player, world.multiworld)
    bt_wr_1f = Region("Baroy Town - Waiting Room - 1F", world.player, world.multiworld)
    bt_wr_2f = Region("Baroy Town - Waiting Room - 2F", world.player, world.multiworld)
    bt_hnt = Region("Baroy Town - House Near Temple", world.player, world.multiworld)
    bt_hbgs = Region("Baroy Town - House by General Store", world.player, world.multiworld)
    bt_rg = Region("Baroy Town - Rebuilding Garage", world.player, world.multiworld)
    bt_i_2f = Region("Baroy Town - Inn - 2F", world.player, world.multiworld)
    bt_mr = Region("Baroy Town - Maintenance Room", world.player, world.multiworld)
    bt_cr = Region("Baroy Town - Control Room", world.player, world.multiworld)
    pt_ph = Region("Pachess Town - Pacifist's House", world.player, world.multiworld)
    pt_mbh = Region("Pachess Town - Mr. Bederay's House", world.player, world.multiworld)
    pt_lfh = Region("Pachess Town - Large Family's House", world.player, world.multiworld)
    pt_i = Region("Pachess Town - Inn", world.player, world.multiworld)
    pt_eh = Region("Pachess Town - Elder's House", world.player, world.multiworld)
    dv_olh_1f = Region("Devour Village - Old Lady's House - 1F", world.player, world.multiworld)
    dv_olh_2f = Region("Devour Village - Old Lady's House - 2F", world.player, world.multiworld)
    dv_i = Region("Devour Village - Inn", world.player, world.multiworld)
    dv_ph = Region("Devour Village - Private House", world.player, world.multiworld)
    dv_ph_vo = Region("Devour Village - Private House - Village Outskirts", world.player, world.multiworld)
    nv_omh = Region("Noluta Village - Old Man's House", world.player, world.multiworld)
    nv_fh = Region("Noluta Village - Frado's House", world.player, world.multiworld)
    nv_i = Region("Noluta Village - Inn", world.player, world.multiworld)
    kv_fh = Region("Kelaso Village - Feenu's House", world.player, world.multiworld)
    kv_i = Region("Kelaso Village - Inn", world.player, world.multiworld)
    kv_kl = Region("Kelaso Village - Kelaso Lodge", world.player, world.multiworld)
    nv_is = Region("Noluta Village - Item Shop", world.player, world.multiworld)
    nv_saas = Region("Noluta Village - Spell and Accessory Shop", world.player, world.multiworld)
    pt_bfh = Region("Pachess Town - Big Family's House", world.player, world.multiworld)
    tv_i = Region("Talta Village - Inn", world.player, world.multiworld)
    jct_i_2f = Region("Jibral Castle Town - Inn - 2F", world.player, world.multiworld)
    ar_c = Region("Ancient Ruins - Caverns", world.player, world.multiworld)
    ff = Region("Flying Fortress", world.player, world.multiworld)
    lw_e = Region("Lot Wilderness - East", world.player, world.multiworld)
    lw_w = Region("Lot Wilderness - West", world.player, world.multiworld)
    dm_1f = Region("Drill Machine - 1F", world.player, world.multiworld)
    dm_2f = Region("Drill Machine - 2F", world.player, world.multiworld)
    ahr_1f = Region("Ancient Hospital Ruins - 1F", world.player, world.multiworld)
    ahr_2f = Region("Ancient Hospital Ruins - 2F", world.player, world.multiworld)
    hdr = Region("Head Doctor's Room", world.player, world.multiworld)
    ahr_3f = Region("Ancient Hospital Ruins - 3F", world.player, world.multiworld)
    ahr_h = Region("Ancient Hospital Ruins - Hall", world.player, world.multiworld)
    ahr_ur = Region("Ancient Hospital Ruins - Urn Room", world.player, world.multiworld)
    ahr_e = Region("Ancient Hospital Ruins - Entrance", world.player, world.multiworld)
    uc = Region("Undersea Caverns", world.player, world.multiworld)
    fotd = Region("Forest of the Dead", world.player, world.multiworld)
    gm = Region("Gul Mountains", world.player, world.multiworld)
    mv_w = Region("Mural Valley - West", world.player, world.multiworld)
    mv_e = Region("Mural Valley - East", world.player, world.multiworld)
    rtj = Region("Road to Jibral", world.player, world.multiworld)
    ff_1f = Region("Flying Fortress - 1F", world.player, world.multiworld)
    ff_2f = Region("Flying Fortress - 2F", world.player, world.multiworld)
    lf = Region("Laser Field", world.player, world.multiworld)
    ur = Region("Underground River", world.player, world.multiworld)
    af = Region("Ancient Factory", world.player, world.multiworld)
    wh = Region("Wire Highlands", world.player, world.multiworld)
    ap_m = Region("Ancient Prison - Moat", world.player, world.multiworld)
    pt_u = Region("Pachess Town - Underground", world.player, world.multiworld)
    nf_1fh = Region("Nene's Fortress - 1F Hallway", world.player, world.multiworld)
    nf_2fh = Region("Nene's Fortress - 2F Hallway", world.player, world.multiworld)
    nf_3fh = Region("Nene's Fortress - 3F Hallway", world.player, world.multiworld)
    nf_4fh = Region("Nene's Fortress - 4F Hallway", world.player, world.multiworld)
    nf_5fh = Region("Nene's Fortress - 5F Hallway", world.player, world.multiworld)
    df = Region("Devour Forest", world.player, world.multiworld)
    ar_f = Region("Ancient Ruins - Forest", world.player, world.multiworld)
    sc_l1 = Region("Sea Cube - Level 1", world.player, world.multiworld)
    sc_l2 = Region("Sea Cube - Level 2", world.player, world.multiworld)
    sc_l3 = Region("Sea Cube - Level 3", world.player, world.multiworld)
    sc_da = Region("Sea Cube - Deepest Area", world.player, world.multiworld)
    sc_h = Region("Sea Cube - Hall", world.player, world.multiworld)
    mb_1f = Region("Mecha Base - 1F", world.player, world.multiworld)
    mb_2f = Region("Mecha Base - 2F", world.player, world.multiworld)
    mb_3f = Region("Mecha Base - 3F", world.player, world.multiworld)
    mb_4f = Region("Mecha Base - 4F", world.player, world.multiworld)
    mb_tf = Region("Mecha Base - Top Floor", world.player, world.multiworld)
    umb_1f = Region("Upper Mecha Base - 1F", world.player, world.multiworld)
    umb_2f = Region("Upper Mecha Base - 2F", world.player, world.multiworld)
    umb_3f = Region("Upper Mecha Base - 3F", world.player, world.multiworld)
    umb_4f = Region("Upper Mecha Base - 4F", world.player, world.multiworld)
    umb_tf = Region("Upper Mecha Base - Top Floor", world.player, world.multiworld)
    pc = Region("Primitive Cube", world.player, world.multiworld)
    pc_l1 = Region("Primitive Cube - Level 1", world.player, world.multiworld)
    pc_l2 = Region("Primitive Cube - Level 2", world.player, world.multiworld)
    pc_cc = Region("Primitive Cube - Cauldron Chamber", world.player, world.multiworld)
    ar = Region("Aurora Ruins", world.player, world.multiworld)
    ef_c = Region("Exile Forest - Caverns", world.player, world.multiworld)
    ts_1b = Region("Treasure Storehouse - 1B", world.player, world.multiworld)
    ts_2b = Region("Treasure Storehouse - 2B", world.player, world.multiworld)
    ts = Region("Treasure Storehouse", world.player, world.multiworld)
    wm = Region("World Map", world.player, world.multiworld)

    regions = [
        tv,
        stc_w,
        lv,
        stc_f,
        mcs,
        mt,
        tvc,
        jct_bt,
        jct,
        jct_cg,
        jc_bh,
        jc_ic,
        av,
        bt,
        bt_gr,
        bt_tb,
        pt,
        dv,
        nv,
        kv,
        kv_u,
        mrc,
        stc_lm,
        jc_1fgh,
        lv_vch_b,
        lv_omh,
        lv_ph_1f,
        lv_th,
        lv_mh_1f,
        tv_ph,
        tv_sh,
        tv_jh_1f,
        tv_jh_2f,
        tv_kh_1f,
        tv_is,
        jct_bt_sr,
        jct_bt_hbtf,
        jct_bt_bo,
        jct_bt_vw,
        jct_bt_saas,
        jct_bt_i_1f,
        jct_bt_i_2f,
        jct_bt_is,
        jct_bt_cj,
        jc_1fgh_k,
        jc_1fgh_gq,
        jc_1fgh_bwq,
        jc_1fgh_mosh,
        jc_1fgh_smh,
        jc_1fgh_zq,
        jc_1fgh_kq,
        jc_1fgh_swq,
        jc_1fgh_eel,
        jc_1fgh_l,
        av_sfh,
        av_sh,
        av_i_2f,
        bt_wr_1f,
        bt_wr_2f,
        bt_hnt,
        bt_hbgs,
        bt_rg,
        bt_i_2f,
        bt_mr,
        bt_cr,
        pt_ph,
        pt_mbh,
        pt_lfh,
        pt_i,
        pt_eh,
        dv_olh_1f,
        dv_olh_2f,
        dv_i,
        dv_ph,
        dv_ph_vo,
        nv_omh,
        nv_fh,
        nv_i,
        kv_fh,
        kv_i,
        kv_kl,
        nv_is,
        nv_saas,
        pt_bfh,
        tv_i,
        jct_i_2f,
        ar_c,
        ff,
        lw_e,
        lw_w,
        dm_1f,
        dm_2f,
        ahr_1f,
        ahr_2f,
        hdr,
        ahr_3f,
        ahr_h,
        ahr_ur,
        ahr_e,
        uc,
        fotd,
        gm,
        mv_w,
        mv_e,
        rtj,
        ff_1f,
        ff_2f,
        lf,
        ur,
        af,
        wh,
        ap_m,
        pt_u,
        nf_1fh,
        nf_2fh,
        nf_3fh,
        nf_4fh,
        nf_5fh,
        df,
        ar_f,
        sc_l1,
        sc_l2,
        sc_l3,
        sc_da,
        sc_h,
        mb_1f,
        mb_2f,
        mb_3f,
        mb_4f,
        mb_tf,
        umb_1f,
        umb_2f,
        umb_3f,
        umb_4f,
        umb_tf,
        pc,
        pc_l1,
        pc_l2,
        pc_cc,
        ar,
        ef_c,
        ts_1b,
        ts_2b,
        ts,
        wm,
    ]

    world.multiworld.regions += regions


def connect_regions(world: BlueDragonWorld) -> None:
    tv = world.get_region("Talta Village")
    stc_w = world.get_region("Sheep Tribe Camp - Wilderness")
    lv = world.get_region("Lago Village")
    stc_f = world.get_region("Sheep Tribe Camp - Forest")
    mcs = world.get_region("Mechat Crash Site")
    mt = world.get_region("Mural Town")
    tvc = world.get_region("Talta Village Camp")
    jct_bt = world.get_region("Jibral Castle Town - Bell Tower")
    jct = world.get_region("Jibral Castle Town")
    jct_cg = world.get_region("Jibral Castle Town - Castle Gate")
    jc_bh = world.get_region("Jibral Castle - Basement Hallway")
    jc_ic = world.get_region("Jibral Castle - Inner Courtyard")
    av = world.get_region("Alumaru Village")
    bt = world.get_region("Baroy Town")
    bt_gr = world.get_region("Baroy Town - Gate Room")
    bt_tb = world.get_region("Baroy Town - Temple Basement")
    pt = world.get_region("Pachess Town")
    dv = world.get_region("Devour Village")
    nv = world.get_region("Noluta Village")
    kv = world.get_region("Kelaso Village")
    kv_u = world.get_region("Kelaso Village - Underground")
    mrc = world.get_region("Mecha Robo Cube")
    stc_lm = world.get_region("Sheep Tribe Camp - Lal Mountains")
    jc_1fgh = world.get_region("Jibral Castle - 1F Great Hall")
    lv_vch_b = world.get_region("Lago Village - Village Chief's House - Basement")
    lv_omh = world.get_region("Lago Village - Old Man's House")
    lv_ph_1f = world.get_region("Lago Village - Plant-Lover's House - 1F")
    lv_th = world.get_region("Lago Village - Town Hall")
    lv_mh_1f = world.get_region("Lago Village - Marumaro's House - 1F")
    tv_ph = world.get_region("Talta Village - Private House")
    tv_sh = world.get_region("Talta Village - Shu's House")
    tv_jh_1f = world.get_region("Talta Village - Jiro's House - 1F")
    tv_jh_2f = world.get_region("Talta Village - Jiro's House - 2F")
    tv_kh_1f = world.get_region("Talta Village - Kluke's House - 1F")
    tv_is = world.get_region("Talta Village - Item Shop")
    jct_bt_sr = world.get_region("Jibral Castle Town - Bell Tower - Shady Room")
    jct_bt_hbtf = world.get_region("Jibral Castle Town - Bell Tower - House by the Fountain")
    jct_bt_bo = world.get_region("Jibral Castle Town - Bell Tower - Bodyguard's Office")
    jct_bt_vw = world.get_region("Jibral Castle Town - Bell Tower - Vase Workshop")
    jct_bt_saas = world.get_region("Jibral Castle Town - Bell Tower - Spell and Accessory Shop")
    jct_bt_i_1f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 1F")
    jct_bt_i_2f = world.get_region("Jibral Castle Town - Bell Tower - Inn - 2F")
    jct_bt_is = world.get_region("Jibral Castle Town - Bell Tower - Item Shop")
    jct_bt_cj = world.get_region("Jibral Castle Town - Bell Tower - Cafe Jibral")
    jc_1fgh_k = world.get_region("Jibral Castle - 1F Great Hall - Kitchen")
    jc_1fgh_gq = world.get_region("Jibral Castle - 1F Great Hall - Guest Quarters")
    jc_1fgh_bwq = world.get_region("Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters")
    jc_1fgh_mosh = world.get_region("Jibral Castle - 1F Great Hall - Minister of State's Hall")
    jc_1fgh_smh = world.get_region("Jibral Castle - 1F Great Hall - Senior Minister's Hall")
    jc_1fgh_zq = world.get_region("Jibral Castle - 1F Great Hall - Zola's Quarters")
    jc_1fgh_kq = world.get_region("Jibral Castle - 1F Great Hall - King's Quarters")
    jc_1fgh_swq = world.get_region("Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters")
    jc_1fgh_eel = world.get_region("Jibral Castle - 1F Great Hall - Eternal Engine Lab")
    jc_1fgh_l = world.get_region("Jibral Castle - 1F Great Hall - Lounge")
    av_sfh = world.get_region("Alumaru Village - Sura-Sura's Friend's House")
    av_sh = world.get_region("Alumaru Village - Scholar's House")
    av_i_2f = world.get_region("Alumaru Village - Inn - 2F")
    bt_wr_1f = world.get_region("Baroy Town - Waiting Room - 1F")
    bt_wr_2f = world.get_region("Baroy Town - Waiting Room - 2F")
    bt_hnt = world.get_region("Baroy Town - House Near Temple")
    bt_hbgs = world.get_region("Baroy Town - House by General Store")
    bt_rg = world.get_region("Baroy Town - Rebuilding Garage")
    bt_i_2f = world.get_region("Baroy Town - Inn - 2F")
    bt_mr = world.get_region("Baroy Town - Maintenance Room")
    bt_cr = world.get_region("Baroy Town - Control Room")
    pt_ph = world.get_region("Pachess Town - Pacifist's House")
    pt_mbh = world.get_region("Pachess Town - Mr. Bederay's House")
    pt_lfh = world.get_region("Pachess Town - Large Family's House")
    pt_i = world.get_region("Pachess Town - Inn")
    pt_eh = world.get_region("Pachess Town - Elder's House")
    dv_olh_1f = world.get_region("Devour Village - Old Lady's House - 1F")
    dv_olh_2f = world.get_region("Devour Village - Old Lady's House - 2F")
    dv_i = world.get_region("Devour Village - Inn")
    dv_ph = world.get_region("Devour Village - Private House")
    dv_ph_vo = world.get_region("Devour Village - Private House - Village Outskirts")
    nv_omh = world.get_region("Noluta Village - Old Man's House")
    nv_fh = world.get_region("Noluta Village - Frado's House")
    nv_i = world.get_region("Noluta Village - Inn")
    kv_fh = world.get_region("Kelaso Village - Feenu's House")
    kv_i = world.get_region("Kelaso Village - Inn")
    kv_kl = world.get_region("Kelaso Village - Kelaso Lodge")
    nv_is = world.get_region("Noluta Village - Item Shop")
    nv_saas = world.get_region("Noluta Village - Spell and Accessory Shop")
    pt_bfh = world.get_region("Pachess Town - Big Family's House")
    tv_i = world.get_region("Talta Village - Inn")
    jct_i_2f = world.get_region("Jibral Castle Town - Inn - 2F")
    ar_c = world.get_region("Ancient Ruins - Caverns")
    ff = world.get_region("Flying Fortress")
    lw_e = world.get_region("Lot Wilderness - East")
    lw_w = world.get_region("Lot Wilderness - West")
    dm_1f = world.get_region("Drill Machine - 1F")
    dm_2f = world.get_region("Drill Machine - 2F")
    ahr_1f = world.get_region("Ancient Hospital Ruins - 1F")
    ahr_2f = world.get_region("Ancient Hospital Ruins - 2F")
    hdr = world.get_region("Head Doctor's Room")
    ahr_3f = world.get_region("Ancient Hospital Ruins - 3F")
    ahr_h = world.get_region("Ancient Hospital Ruins - Hall")
    ahr_ur = world.get_region("Ancient Hospital Ruins - Urn Room")
    ahr_e = world.get_region("Ancient Hospital Ruins - Entrance")
    uc = world.get_region("Undersea Caverns")
    fotd = world.get_region("Forest of the Dead")
    gm = world.get_region("Gul Mountains")
    mv_w = world.get_region("Mural Valley - West")
    mv_e = world.get_region("Mural Valley - East")
    rtj = world.get_region("Road to Jibral")
    ff_1f = world.get_region("Flying Fortress - 1F")
    ff_2f = world.get_region("Flying Fortress - 2F")
    lf = world.get_region("Laser Field")
    ur = world.get_region("Underground River")
    af = world.get_region("Ancient Factory")
    wh = world.get_region("Wire Highlands")
    ap_m = world.get_region("Ancient Prison - Moat")
    pt_u = world.get_region("Pachess Town - Underground")
    nf_1fh = world.get_region("Nene's Fortress - 1F Hallway")
    nf_2fh = world.get_region("Nene's Fortress - 2F Hallway")
    nf_3fh = world.get_region("Nene's Fortress - 3F Hallway")
    nf_4fh = world.get_region("Nene's Fortress - 4F Hallway")
    nf_5fh = world.get_region("Nene's Fortress - 5F Hallway")
    df = world.get_region("Devour Forest")
    ar_f = world.get_region("Ancient Ruins - Forest")
    sc_l1 = world.get_region("Sea Cube - Level 1")
    sc_l2 = world.get_region("Sea Cube - Level 2")
    sc_l3 = world.get_region("Sea Cube - Level 3")
    sc_da = world.get_region("Sea Cube - Deepest Area")
    sc_h = world.get_region("Sea Cube - Hall")
    mb_1f = world.get_region("Mecha Base - 1F")
    mb_2f = world.get_region("Mecha Base - 2F")
    mb_3f = world.get_region("Mecha Base - 3F")
    mb_4f = world.get_region("Mecha Base - 4F")
    mb_tf = world.get_region("Mecha Base - Top Floor")
    umb_1f = world.get_region("Upper Mecha Base - 1F")
    umb_2f = world.get_region("Upper Mecha Base - 2F")
    umb_3f = world.get_region("Upper Mecha Base - 3F")
    umb_4f = world.get_region("Upper Mecha Base - 4F")
    umb_tf = world.get_region("Upper Mecha Base - Top Floor")
    pc = world.get_region("Primitive Cube")
    pc_l1 = world.get_region("Primitive Cube - Level 1")
    pc_l2 = world.get_region("Primitive Cube - Level 2")
    pc_cc = world.get_region("Primitive Cube - Cauldron Chamber")
    ar = world.get_region("Aurora Ruins")
    ef_c = world.get_region("Exile Forest - Caverns")
    ts_1b = world.get_region("Treasure Storehouse - 1B")
    ts_2b = world.get_region("Treasure Storehouse - 2B")
    ts = world.get_region("Treasure Storehouse")
    wm = world.get_region("World Map")

    # Talta Village
    tv.connect(wm, "Talta Village to World Map") 
    wm.connect(tv, "World Map to Talta Village")
    tv.connect(ar_c, "Talta Village to Ancient Ruins - Caverns") 	# One-Way
    tv.connect(tv_ph, "Talta Village to Talta Village - Private House") 
    tv_ph.connect(tv, "Talta Village - Private House to Talta Village")
    tv.connect(tv_sh, "Talta Village to Talta Village - Shu's House") 
    tv_sh.connect(tv, "Talta Village - Shu's House to Talta Village")
    tv.connect(tv_jh_1f, "Talta Village to Talta Village - Jiro's House - 1F") 
    tv_jh_1f.connect(tv, "Talta Village - Jiro's House - 1F to Talta Village")
    tv.connect(tv_kh_1f, "Talta Village to Talta Village - Kluke's House - 1F") 
    tv_kh_1f.connect(tv, "Talta Village - Kluke's House - 1F to Talta Village")
    tv.connect(tv_is, "Talta Village to Talta Village - Item Shop") 
    tv_is.connect(tv, "Talta Village - Item Shop to Talta Village")
    tv.connect(tv_i, "Talta Village to Talta Village - Inn") 
    tv_i.connect(tv, "Talta Village - Inn to Talta Village")

    # Sheep Tribe Camp - Wilderness

    # Lago Village

    # Sheep Tribe Camp - Forest

    # Mechat Crash Site

    # Mural Town

    # Talta Village Camp

    # Jibral Castle Town - Bell Tower

    # Jibral Castle Town

    # Jibral Castle Town - Castle Gate

    # Jibral Castle - Basement Hallway

    # Jibral Castle - Inner Courtyard

    # Alumaru Village

    # Baroy Town

    # Baroy Town - Gate Room

    # Baroy Town - Temple Basement

    # Pachess Town

    # Devour Village

    # Noluta Village

    # Kelaso Village

    # Kelaso Village - Underground

    # Mecha Robo Cube

    # Sheep Tribe Camp - Lal Mountains

    # Jibral Castle - 1F Great Hall

    # Lago Village - Village Chief's House - Basement

    # Lago Village - Old Man's House

    # Lago Village - Plant-Lover's House - 1F

    # Lago Village - Town Hall

    # Lago Village - Marumaro's House - 1F

    # Talta Village - Private House

    # Talta Village - Shu's House

    # Talta Village - Jiro's House - 1F

    # Talta Village - Jiro's House - 2F

    # Talta Village - Kluke's House - 1F

    # Talta Village - Item Shop

    # Jibral Castle Town - Bell Tower - Shady Room

    # Jibral Castle Town - Bell Tower - House by the Fountain

    # Jibral Castle Town - Bell Tower - Bodyguard's Office

    # Jibral Castle Town - Bell Tower - Vase Workshop

    # Jibral Castle Town - Bell Tower - Spell and Accessory Shop

    # Jibral Castle Town - Bell Tower - Inn - 1F

    # Jibral Castle Town - Bell Tower - Inn - 2F

    # Jibral Castle Town - Bell Tower - Item Shop

    # Jibral Castle Town - Bell Tower - Cafe Jibral

    # Jibral Castle - 1F Great Hall - Kitchen

    # Jibral Castle - 1F Great Hall - Guest Quarters

    # Jibral Castle - 1F Great Hall - Blademasters' Waiting Quarters

    # Jibral Castle - 1F Great Hall - Minister of State's Hall

    # Jibral Castle - 1F Great Hall - Senior Minister's Hall

    # Jibral Castle - 1F Great Hall - Zola's Quarters

    # Jibral Castle - 1F Great Hall - King's Quarters

    # Jibral Castle - 1F Great Hall - Soldiers' Waiting Quarters

    # Jibral Castle - 1F Great Hall - Eternal Engine Lab

    # Jibral Castle - 1F Great Hall - Lounge

    # Alumaru Village - Sura-Sura's Friend's House

    # Alumaru Village - Scholar's House

    # Alumaru Village - Inn - 2F

    # Baroy Town - Waiting Room - 1F

    # Baroy Town - Waiting Room - 2F

    # Baroy Town - House Near Temple

    # Baroy Town - House by General Store

    # Baroy Town - Rebuilding Garage

    # Baroy Town - Inn - 2F

    # Baroy Town - Maintenance Room

    # Baroy Town - Control Room

    # Pachess Town - Pacifist's House

    # Pachess Town - Mr. Bederay's House

    # Pachess Town - Large Family's House

    # Pachess Town - Inn

    # Pachess Town - Elder's House

    # Devour Village - Old Lady's House - 1F

    # Devour Village - Old Lady's House - 2F

    # Devour Village - Inn

    # Devour Village - Private House

    # Devour Village - Private House - Village Outskirts

    # Noluta Village - Old Man's House

    # Noluta Village - Frado's House

    # Noluta Village - Inn

    # Kelaso Village - Feenu's House

    # Kelaso Village - Inn

    # Kelaso Village - Kelaso Lodge

    # Noluta Village - Item Shop

    # Noluta Village - Spell and Accessory Shop

    # Pachess Town - Big Family's House

    # Talta Village - Inn

    # Jibral Castle Town - Inn - 2F

    # Ancient Ruins - Caverns

    # Flying Fortress

    # Lot Wilderness - East

    # Lot Wilderness - West

    # Drill Machine - 1F

    # Drill Machine - 2F

    # Ancient Hospital Ruins - 1F

    # Ancient Hospital Ruins - 2F

    # Head Doctor's Room

    # Ancient Hospital Ruins - 3F

    # Ancient Hospital Ruins - Hall

    # Ancient Hospital Ruins - Urn Room

    # Ancient Hospital Ruins - Entrance

    # Undersea Caverns

    # Forest of the Dead

    # Gul Mountains

    # Mural Valley - West

    # Mural Valley - East

    # Road to Jibral

    # Flying Fortress - 1F

    # Flying Fortress - 2F

    # Laser Field

    # Underground River

    # Ancient Factory

    # Wire Highlands

    # Ancient Prison - Moat

    # Pachess Town - Underground

    # Nene's Fortress - 1F Hallway

    # Nene's Fortress - 2F Hallway

    # Nene's Fortress - 3F Hallway

    # Nene's Fortress - 4F Hallway

    # Nene's Fortress - 5F Hallway

    # Devour Forest

    # Ancient Ruins - Forest

    # Sea Cube - Level 1

    # Sea Cube - Level 2

    # Sea Cube - Level 3

    # Sea Cube - Deepest Area

    # Sea Cube - Hall

    # Mecha Base - 1F

    # Mecha Base - 2F

    # Mecha Base - 3F

    # Mecha Base - 4F

    # Mecha Base - Top Floor

    # Upper Mecha Base - 1F

    # Upper Mecha Base - 2F

    # Upper Mecha Base - 3F

    # Upper Mecha Base - 4F

    # Upper Mecha Base - Top Floor

    # Primitive Cube

    # Primitive Cube - Level 1

    # Primitive Cube - Level 2

    # Primitive Cube - Cauldron Chamber

    # Aurora Ruins

    # Exile Forest - Caverns

    # Treasure Storehouse - 1B

    # Treasure Storehouse - 2B

    # Treasure Storehouse

    # World Map

