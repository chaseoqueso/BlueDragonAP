import json
import sys
import re
from bidict import bidict
from options import SanityType

if __name__ == "__main__":
    sys.path.append('../..')

from BaseClasses import Item, ItemClassification

GENERATE_ENTRANCE_MAPPINGS = True

def generate_files():
    with open("data/Treasure.json", "r", encoding="utf-8") as t_file,\
      open("data/Locations.json", "r", encoding="utf-8") as l_file,\
      open("data/Items.json", "r", encoding="utf-8") as i_file,\
      open("entrance_mappings.json", "r") as entrance_dict,\
      open("chest_names.json", "r") as chest_json,\
      open("skillsanity.json", "r") as skills_json,\
      open("items_template.py", "r") as items_templ,\
      open("locations_template.py", "r") as locations_templ,\
      open("regions_template.py", "r") as regions_templ,\
      open("items.py", "w") as items_py,\
      open("locations.py", "w") as locations_py,\
      open("regions.py", "w") as regions_py,\
      open("id_table.json", "w") as chest_table_json:
        region_set : set[str] = set()
        regions_by_sanity : dict[SanityType, dict[str, set[str]]] = {}                          # { SanityType: { option_condition: set{ region_name }}}
        location_set : set[str] = set()
        locations_by_region_and_sanity : dict[SanityType, dict[str, dict[str, set[str]]]] = {}  # { SanityType: { option_condition: { region_name: set{ location_name }}}}
        item_set : set[str] = set()
        item_quantities_by_sanity : dict[SanityType, dict[str, dict[str, int]]] = {}            # { SanityType: { option_condition: { item_name : quantity }}}

        default_item_classifications : dict[str, str] = {}

        treasure_dict = json.load(t_file)
        location_dict = json.load(l_file)
        item_dict = json.load(i_file)
        entrance_dict = json.load(entrance_dict)
        chest_name_dict = json.load(chest_json)
        skill_dict = json.load(skills_json)

        chest_loc_table : bidict[str, str] = bidict()
        chest_id_table : dict[str, int] = {}
        regions_to_var_names : bidict[str, str] = bidict()

        # Chestsanity
        condition = 'world.options.chestsanity == "true"'
        for treasure in treasure_dict["rows"]:
            if treasure["kind"] == "chest":
                t_location_id = treasure["location"]
                t_map_id = treasure["map"]
                t_qty = treasure["qty"]

                # Generate the item name for this treasure
                if "medals" in treasure and treasure["medals"]:
                    t_item_name = "Medals"
                    # if we want medals to be a single AP item with a randomized amount when received
                    # t_qty = 1
                elif "gold" in treasure and treasure["gold"]:
                    t_item_name = "Gold"
                else:
                    t_item_id = treasure["item"]
                    t_item = item_dict["rows"][str(t_item_id)]
                    t_item_name = t_item["name"]

                ap_item_name = f'{t_item_name}{f' x {t_qty}' if t_qty>1 else ''}'


                # Generate the region name for this treasure
                ap_region_name = get_ap_region_name(location_dict, t_location_id, t_map_id)

                if ap_region_name == None:
                    ap_region_name = f'Missing Region {t_location_id} - {t_map_id}'
                    print(f'Missing: {t_location_id} - {t_map_id}:')

                # Add the region if it didn't exist or increment the number of chests found in that region already
                if SanityType.CHEST not in regions_by_sanity:
                    regions_by_sanity[SanityType.CHEST] = {}
                    regions_by_sanity[SanityType.CHEST][condition] = set()

                if ap_region_name not in regions_by_sanity[SanityType.CHEST]:
                    region_set.add(ap_region_name)
                    regions_by_sanity[SanityType.CHEST][condition].add(ap_region_name)
                    # regions_with_chest_count[ap_region_name] = 1
                    var_name = create_var_name(ap_region_name, "map")
                    regions_to_var_names[ap_region_name] = var_name
                else:
                    # regions_with_chest_count[ap_region_name] += 1
                    var_name = regions_to_var_names[ap_region_name]

                # Generate the correct location name
                chest_id = treasure["entry"]
                if t_location_id == "world":
                    base_location_str = "World Map"
                else:
                    # chest_id = regions_with_chest_count[ap_region_name]
                    base_location_str = f'{ap_region_name}'

                if var_name in chest_name_dict and str(chest_id) in chest_name_dict[var_name]:
                    chest_name = chest_name_dict[var_name][str(chest_id)]
                else:
                    chest_name = f'Chest ID #{chest_id}'

                location_name = f'{base_location_str} {chest_name}'

                # Add the location to the region dict
                if location_name not in location_set:
                    location_set.add(location_name)
                    
                    if SanityType.CHEST not in locations_by_region_and_sanity:
                        locations_by_region_and_sanity[SanityType.CHEST] = {}
                        locations_by_region_and_sanity[SanityType.CHEST][condition] = {}

                    if ap_region_name not in locations_by_region_and_sanity[SanityType.CHEST][condition]:
                        locations_by_region_and_sanity[SanityType.CHEST][condition][ap_region_name] = set()

                    locations_by_region_and_sanity[SanityType.CHEST][condition][ap_region_name].add(location_name)
                    chest_loc_table[f'{t_map_id}_{chest_id}'] = location_name

                # Add the item to the id dict if not present, or increment the number of copies of the item
                if SanityType.CHEST not in item_quantities_by_sanity:
                    item_quantities_by_sanity[SanityType.CHEST] = {}
                    item_quantities_by_sanity[SanityType.CHEST][condition] = {}

                if ap_item_name in item_set:
                    item_quantities_by_sanity[SanityType.CHEST][condition][ap_item_name] += 1
                else:
                    item_set.add(ap_item_name)
                    item_quantities_by_sanity[SanityType.CHEST][condition][ap_item_name] = 1
                    default_item_classifications[ap_item_name] = "ItemClassification.useful"

        # Shopsanity
        

        # Warpsanity
        warp_points = [
            "Drill Machine",
            "Ancient Hospital Ruins",
            "Lago Village",
            "Forest Camp",
            "Forest of the Dead",
            "Gul Mountains",
            "Talta Village",
            "Mural Town",
            "Jibral Castle Town",
            "Alumaru Village",
            "Laser Field",
            "Baroy Town",
            "Ancient Factory",
            "Ancient Prison - Moat",
            "Pachess Town",
            "Devour Village",
            "Noluta Village",
            "Lal Mountains Camp",
            "Kelaso Village",
            "Sea Cube",
            "Mecha-Robo Cube",
            "Primitive Cube",
            "Primitive Cube - Cauldron Chamber"
        ]

        region_set.add("Warp Points")
        regions_to_var_names["Warp Points"] = "warps"
        regions_by_sanity[SanityType.WARP] = {}
        locations_by_region_and_sanity[SanityType.WARP] = {}
        item_quantities_by_sanity[SanityType.WARP] = {}
        
        # option_warp_points
        condition = 'world.options.warpsanity == "warp_points"'
        regions_by_sanity[SanityType.WARP][condition] = {"Warp Points"}
        locations_by_region_and_sanity[SanityType.WARP][condition] = {}
        locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"] = set()
        item_quantities_by_sanity[SanityType.WARP][condition] = {}
        for warp_point in warp_points:
            location_name = f'Activate Warp Device - {warp_point}'
            locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"].add(location_name)

            item_name = f'Warp Point Unlock - {warp_point}'
            item_set.add(item_name)
            item_quantities_by_sanity[SanityType.WARP][condition][item_name] = 1
            default_item_classifications[item_name] = "ItemClassification.progression"
        
        # option_warp_keys
        condition = 'world.options.warpsanity == "warp_keys"'
        regions_by_sanity[SanityType.WARP][condition] = {"Warp Points"}
        locations_by_region_and_sanity[SanityType.WARP][condition] = {}
        locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"] = set()
        item_quantities_by_sanity[SanityType.WARP][condition] = {}
        for i in range(len(warp_points)):
            location_name = f'Defeat Winking Patroller Boss Reward {i}'
            locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"].add(location_name)

        item_name = "Warp Key"
        item_set.add(item_name)
        item_quantities_by_sanity[SanityType.WARP][condition][item_name] = len(warp_points)
        default_item_classifications[item_name] = "ItemClassification.progression"
        
        # option_warp_points_and_keys
        condition = 'world.options.warpsanity == "warp_points_and_keys"'
        regions_by_sanity[SanityType.WARP][condition] = {"Warp Points"}
        locations_by_region_and_sanity[SanityType.WARP][condition] = {}
        locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"] = set()
        item_quantities_by_sanity[SanityType.WARP][condition] = {}
        for warp_point in warp_points:
            location_name = f'Activate Warp Device - {warp_point}'
            locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"].add(location_name)

        item_name = "Warp Key"
        item_set.add(item_name)
        item_quantities_by_sanity[SanityType.WARP][condition][item_name] = len(warp_points)
        default_item_classifications[item_name] = "ItemClassification.progression"


        # Skillsanity
        skillsanity_options = ["no_requirements_global", "requires_rank_global", "no_requirements_per_character", "requires_rank_per_character"]
        character_names = ["Shu", "Jiro", "Kluke", "Marumaro", "Zola"]
        regions_by_sanity[SanityType.SKILL] = {}
        locations_by_region_and_sanity[SanityType.SKILL] = {}
        item_quantities_by_sanity[SanityType.SKILL] = {}
        skill_ranks: dict[str, int] = {}
        for option in skillsanity_options:
            condition = f'world.options.skillsanity == "{option}"'
            locations_by_region_and_sanity[SanityType.SKILL][condition] = {}
            item_quantities_by_sanity[SanityType.SKILL][condition] = {}
            regions_by_sanity[SanityType.SKILL][condition] = set()
            for class_name, skills in skill_dict.items():
                if "per" in option:
                    names = character_names
                else:
                    names = [None]

                for character in names:
                    # Add region for class/character combo
                    skill_region = f'Class {class_name}{f' - {character}' if character else ""}'
                    if skill_region not in region_set:
                        region_set.add(skill_region)
                        regions_to_var_names[skill_region] = f'{"_".join(skill_region.replace("-", "").split())}'.lower()

                    regions_by_sanity[SanityType.SKILL][condition].add(skill_region)
                    if skill_region not in locations_by_region_and_sanity[SanityType.SKILL][condition]:
                        print(f'{condition} - {skill_region}')
                        locations_by_region_and_sanity[SanityType.SKILL][condition][skill_region] = set()

                    # Add skill locations and items
                    for rank, skill in skills.items():
                        skill_location = f'{skill_region} - Rank {rank}'
                        locations_by_region_and_sanity[SanityType.SKILL][condition][skill_region].add(skill_location)

                        skill_item = f'{skill_region} - {skill}'
                        item_set.add(skill_item)
                        item_quantities_by_sanity[SanityType.SKILL][condition][skill_item] = 1
                        default_item_classifications[skill_item] = "ItemClassification.progression"

                        skill_ranks[skill] = int(rank)


        # Generate files
        sanity_names = {
            SanityType.CHEST: "chestsanity",
            SanityType.WARP: "warpsanity",
            # SanityType.SHOP: "shopsanity",
            SanityType.SKILL: "skillsanity",
        }

        # generate regions.py
        regions = sorted(region_set)
        for line in regions_templ:
            if "pass" not in line:
                regions_py.write(line)

            if "REGION_ABBREVIATIONS" in line:
                for region_name in regions:
                    regions_py.write(f'    "{regions_to_var_names[region_name]}" : "{region_name}",\n')

            if "# Generated Regions" in line:
                for sanity_type, sanity_name in sanity_names.items():
                    for option_condition, regions_for_option in regions_by_sanity[sanity_type].items():
                        regions_py.write(f'    if {option_condition}:\n')
                        for region_name in regions_for_option:
                            regions_py.write(f'        regions.add(Region("{region_name}", world.player, world.multiworld))\n')

            if "def connect_regions" in line:
                for sanity_type, sanity_name in sanity_names.items():
                    for option_condition, regions_for_option in regions_by_sanity[sanity_type].items():
                        regions_py.write(f'    if {option_condition}:\n')
                        for region_name in regions:
                            if region_name in regions_for_option:
                                regions_py.write(f'        {regions_to_var_names[region_name]} = world.get_region("{region_name}")\n')
                        regions_py.write("\n")
                        # for region_abbr, entrance_list in entrance_dict.items():
                        for region_name in regions_for_option:
                            region_abbr = regions_to_var_names[region_name] 

                            regions_py.write(f'    # {region_name}\n')
                            if region_abbr not in entrance_dict:
                                continue

                            for dest_abbr, rules in entrance_dict[region_abbr].items():
                                dest_name = regions_to_var_names[dest_abbr] 

                                one_way = "one-way" in rules
                                regions_py.write(f'    {region_abbr}.connect({dest_abbr}, "{region_name} to {dest_name}") {"\t# One-Way" if one_way else ""}\n')
                                if not one_way:
                                    regions_py.write(f'    {dest_abbr}.connect({region_abbr}, "{dest_name} to {region_name}")\n')
                            regions_py.write("\n")
                

        # generate locations.py
        for line in locations_templ:
            if "pass" not in line:
                locations_py.write(line)

            if "LOCATION_NAME_TO_ID = {" in line:
                id = 0
                visited = set()
                for sanity_type, sanity_name in sanity_names.items():
                    sanity_header = f'# {sanity_name} #'
                    locations_py.write(f'\n    {"#" * len(sanity_header)}\n')
                    locations_py.write(f'    {sanity_header}\n')
                    locations_py.write(f'    {"#" * len(sanity_header)}\n\n')
                    for option_condition, locations_by_region in locations_by_region_and_sanity[sanity_type].items():
                        for region_name in regions:
                            if region_name not in locations_by_region:
                                continue
                            locations = sorted(locations_by_region[region_name])
                            header_written = False
                            for location in locations:
                                if location not in visited:
                                    visited.add(location)
                                    if not header_written:
                                        header_written = True
                                        locations_py.write(f'    # {region_name}\n')
                                    locations_py.write(f'    "{location}" : {id},\n')
                                    if sanity_type == SanityType.CHEST:
                                        chest_id_table[chest_loc_table.inv[location]] = id
                                    id += 1

            if "def create_regular_locations" in line:
                for sanity_type, sanity_name in sanity_names.items():
                    for option_condition, regions_for_option in regions_by_sanity[sanity_type].items():
                        locations_py.write(f'\n    if {option_condition}:\n')
                        for region_name in regions_for_option:
                            locations_py.write(f'        {regions_to_var_names[region_name]} = world.get_region("{region_name}")\n')

                        locations_py.write("\n")
                        for region_name, location_list in locations_by_region_and_sanity[sanity_type][option_condition].items():
                            locations_py.write(f'        {regions_to_var_names[region_name]}.add_locations(get_location_names_with_ids([\n')
                            locations = sorted(location_list)
                            for location in locations:
                                locations_py.write(f'            "{location}",\n')
                            locations_py.write(f'        ]))\n')


        # generate items.py
        for line in items_templ:
            if "pass" not in line:
                items_py.write(line)

            if "ITEM_NAME_TO_ID = {" in line:
                id = 0
                items = sorted(item_set)
                for item in items:
                    items_py.write(f'    "{item}" : {id},\n')

            if "DEFAULT_ITEM_CLASSIFICATIONS = {" in line:
                for item, classification in default_item_classifications.items():
                    items_py.write(f'    "{item}" : {classification},\n')

            if "# Generated Items" in line:
                for sanity_type, sanity_name in sanity_names.items():
                    for option_condition, item_quantities in item_quantities_by_sanity[sanity_type].items():
                        items_py.write(f'\n    if {option_condition}:\n')
                        for item, qty in item_quantities.items():
                            for _ in range(qty):
                                items_py.write(f'        itempool.append(world.create_item("{item}"))\n')


        # generate id_table.json
        chest_table_json.write("{\n")
        first = True
        for ingame_id, ap_id in chest_id_table.items():
            chest_table_json.write(f'{",\n" if not first else ""}\t"{ingame_id}": {ap_id}')
            first = False
        chest_table_json.write("\n}")


        # generate warp_map.json
        if GENERATE_ENTRANCE_MAPPINGS:
            with open("warp_map.json", "w") as warp_map_json:
                warp_map: dict[str, set[str]] = {}
                for location_id, loc_dict in location_dict["rows"].items():
                    if "maps" not in loc_dict:
                        print(f'No Maps: {loc_dict["name"] if "name" in loc_dict else location_id}')
                        continue

                    map_id = loc_dict["maps"][0]["id"]
                    name = get_ap_region_name(location_dict, location_id, map_id)
                    if name == None:
                        print(f'Missing Location: {location_id}')
                        continue

                    if "warps" in loc_dict:
                        for warp in loc_dict["warps"]:
                            if "map" in warp and "name" in warp:
                                warp_name = get_ap_region_name(location_dict, location_id, warp["map"])
                                if warp_name == None:
                                    print(f'No Warp Name: {warp["name"]}')
                                    continue

                                if name == warp_name:
                                    continue

                                if name not in warp_map:
                                    warp_map[name] = set()
                                warp_map[name].add(warp_name)

                                if warp_name not in warp_map:
                                    warp_map[warp_name] = set()
                                warp_map[warp_name].add(name)

                    if "category" in loc_dict and loc_dict["category"] == "town":
                        if name not in warp_map:
                            warp_map[name] = set()
                        warp_map[name].add("World Map")

                        if "World Map" not in warp_map:
                            warp_map["World Map"] = set()
                        warp_map["World Map"].add(name)
                        
                    else:
                        print(f'Missing Warps: {loc_dict["name"] if "name" in loc_dict else location_id}')

                warp_map_ap_regions_only: dict[str, set[str]] = {}
                for source, dest_list in warp_map.items():
                    if source in regions_to_var_names:
                        if source not in warp_map_ap_regions_only:
                            warp_map_ap_regions_only[source] = set()
                    else:
                        continue

                    for dest in dest_list:
                        if dest in regions_to_var_names:
                            warp_map_ap_regions_only[source].add(dest)
                        else:
                            visited: set[str] = set()
                            unvisited: set[str] = {dest}
                            while len(unvisited) > 0:
                                add: set[str] = set()
                                remove: set[str] = set()
                                for dest in unvisited:
                                    visited.add(dest)

                                    if dest in regions_to_var_names:
                                        warp_map_ap_regions_only[source].add(dest)
                                    else:
                                        add.update(warp_map[dest])

                                    remove.add(dest)
                                    
                                unvisited.update(add)
                                unvisited.difference_update(remove)
                                unvisited.difference_update(visited)


                for region_name in regions_to_var_names:
                    if region_name not in warp_map_ap_regions_only:
                        warp_map_ap_regions_only[region_name] = set()

                warp_map_json.write("{\n")
                first = True
                for source, dest_list in warp_map_ap_regions_only.items():
                    warp_map_json.write(f'{",\n" if not first else ""}    "{regions_to_var_names[source]}" : {{\n')
                    first = False
                    inner_first = True
                    if len(dest_list) == 0:
                        warp_map_json.write(f'        "MISSING ENTRANCES" : {{}}')
                    for dest in dest_list:
                        warp_map_json.write(f'{",\n" if not inner_first else ""}        "{regions_to_var_names[dest]}" : {{\n        }}')
                        inner_first = False
                    warp_map_json.write("\n    }")
                warp_map_json.write("\n}")

def create_var_name(ap_region_name, prefix=""):
    return f'{prefix}_' + "".join(["_" if s == "-" else s if s[0] in "1234567890" else s[0] for s in ap_region_name.split(" ")]).lower()


def get_ap_region_name(locations, t_location_id, t_map_id):
    ap_region_name = None

    if t_location_id == "world":                # World Map
        ap_region_name = "World Map"
    elif t_location_id == "dg25_03":            # Sea Cube Level 3
        ap_region_name = "Sea Cube - Level 3" 

    if ap_region_name == None and "rooms" in locations["rows"][t_location_id]:
        for room in locations["rows"][t_location_id]["rooms"]:
            if room["id"] == t_map_id and "name" in room:
                if t_location_id == "bi47":         # Jibral Inn
                    ap_region_name = f'Jibral Castle Town - {room["name"]}'
                else:
                    ap_region_name = f'{locations["rows"][t_location_id]["name"]} - {room["name"]}'
                break

    if ap_region_name == None and "maps" in locations["rows"][t_location_id]:
        for map in locations["rows"][t_location_id]["maps"]:
            if map["id"] == t_map_id:
                if "name" in map:
                    ap_region_name = map["name"]
                break

    return ap_region_name


if __name__ == "__main__":
    generate_files()