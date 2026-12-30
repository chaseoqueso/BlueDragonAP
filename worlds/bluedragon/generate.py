import json
import string
from typing import Any
from bidict import bidict
from options import SanityType
from generate_location_data import AreaType, Location, Chest, ChestType

from BaseClasses import Item, ItemClassification

def generate_files(generate_entrances_json = False, generate_chest_names = False):
    with open("data/Items.json", "r", encoding="utf-8") as i_file,\
      open("entrances.json", "r") as entrance_json,\
      open("location_data.json", "r") as location_data,\
      open("chest_names.json", "r") as chest_json,\
      open("skillsanity.json", "r") as skills_json,\
      open("items_template.py", "r") as items_templ,\
      open("locations_template.py", "r") as locations_templ,\
      open("regions_template.py", "r") as regions_templ,\
      open("generated/items.py", "w+") as items_py,\
      open("generated/locations.py", "w+") as locations_py,\
      open("generated/regions.py", "w+") as regions_py,\
      open("generated/id_table.json", "w+") as chest_table_json:
        region_set : set[str] = set()
        regions_by_sanity : dict[SanityType, dict[str, set[str]]] = {}                          # { SanityType: { option_condition: set{ region_name }}}
        location_set : set[str] = set()
        locations_by_region_and_sanity : dict[SanityType, dict[str, dict[str, set[str]]]] = {}  # { SanityType: { option_condition: { region_name: set{ location_name }}}}
        item_set : set[str] = set()
        item_quantities_by_sanity : dict[SanityType, dict[str, dict[str, int]]] = {}            # { SanityType: { option_condition: { item_name : quantity }}}

        default_item_classifications : dict[str, str] = { "Nothing" : "ItemClassification.filler"}

        item_dict = json.load(i_file)
        location_dict: dict = json.load(location_data)
        skill_dict = json.load(skills_json)

        if generate_chest_names:
            chest_name_dict: dict[str, dict[str, str]] = {}
        else:
            chest_name_dict: dict[str, dict[str, str]] = json.load(chest_json)

        if generate_entrances_json:
            entrance_dict: dict[str, dict[str, Any]] = {}
        else:
            entrance_dict: dict[str, dict[str, Any]] = json.load(entrance_json)

        chest_loc_table : bidict[str, str] = bidict()
        chest_id_table : dict[str, int] = {}
        regions_to_var_names : bidict[str, str] = bidict()

        # Chestsanity
        condition = 'world.options.chestsanity'
        regions_by_sanity[SanityType.CHEST] = {}
        regions_by_sanity[SanityType.CHEST][condition] = set()

        previous_location_count = 0
        previous_item_count = 0
        for map_id, location in location_dict.items():
            ap_region_name = location["name"]

            # Some locations have multiple maps, so duplicates may exist
            if ap_region_name in region_set:
                print(f'Found duplicate region "{ap_region_name}"')
            else:
                region_set.add(ap_region_name)
                regions_by_sanity[SanityType.CHEST][condition].add(ap_region_name)
                regions_to_var_names[ap_region_name] = create_var_name(ap_region_name, "map")

            if "chests" in location:
                for chest in location["chests"]:
                    chest_type = ChestType(int(chest["type"]))
                    if chest_type == ChestType.MEDALS:
                        item_name = "Medals"
                        # if we want medals to be a single AP item with a randomized amount when received
                        # t_qty = 1
                    elif chest_type == ChestType.GOLD:
                        item_name = "Gold"
                    else:
                        item_id = chest["item_id"]
                        item = item_dict["rows"][str(item_id)]
                        item_name = item["name"]

                    ap_item_name = f'{item_name}{f' x {chest["item_qty"]}' if chest["item_qty"]>1 else ''}'

                    # Generate the correct location name
                    chest_id = chest["id"]
                    if int(location["area_type"]) == AreaType.WORLD.value:
                        base_location_str = f'World Map - {ap_region_name}'
                    else:
                        base_location_str = f'{ap_region_name}'

                    if generate_chest_names or not(ap_region_name in chest_name_dict and str(chest_id) in chest_name_dict[ap_region_name]):
                        if ap_region_name not in chest_name_dict:
                            chest_name_dict[ap_region_name] = {}
                        chest_name_dict[ap_region_name][str(chest_id)] = f'Chest ID #{chest_id}'
                    
                    chest_name = chest_name_dict[ap_region_name][str(chest_id)]

                    ap_location_name = f'{base_location_str} {chest_name}'

                    # Because duplicate maps for the same region exist, chests may be duplicated, in which case 
                    # both the location and item should only be added if this location (chest) hasn't been added yet
                    if ap_location_name in location_set:
                        print(f'Ignoring duplicate location "{ap_location_name}" containing item "{ap_item_name}"')
                    else:
                        location_set.add(ap_location_name)
                        
                        if SanityType.CHEST not in locations_by_region_and_sanity:
                            locations_by_region_and_sanity[SanityType.CHEST] = {}
                            locations_by_region_and_sanity[SanityType.CHEST][condition] = {}

                        if ap_region_name not in locations_by_region_and_sanity[SanityType.CHEST][condition]:
                            locations_by_region_and_sanity[SanityType.CHEST][condition][ap_region_name] = set()

                        locations_by_region_and_sanity[SanityType.CHEST][condition][ap_region_name].add(ap_location_name)
                        chest_loc_table[f'{AreaType(int(location["area_type"]))}{location["id"]}_{chest_id}'] = ap_location_name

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

                location_count = 0
                for region, locations in locations_by_region_and_sanity[SanityType.CHEST][condition].items():
                    location_count += len(locations)

                item_count = 0
                for item_name, qty in item_quantities_by_sanity[SanityType.CHEST][condition].items():
                    item_count += qty

                print(f'{ap_region_name} added {location_count - previous_location_count} locations and {item_count - previous_item_count} items')
                if location_count - previous_location_count != item_count - previous_item_count:
                    print("LOCATION/ITEM MISMATCH")

                previous_location_count = location_count
                previous_item_count = item_count
            
        print(f'Found a total of {previous_location_count} chest locations and {previous_item_count} chest items')

        if generate_chest_names:
            with open("generated/chest_names.json", "w+") as chest_json:
                json.dump(chest_name_dict, chest_json, indent=4)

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
            ap_location_name = f'Activate Warp Device - {warp_point}'
            locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"].add(ap_location_name)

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
            ap_location_name = f'Defeat Winking Patroller Boss Reward {i+1}'
            locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"].add(ap_location_name)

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
            ap_location_name = f'Activate Warp Device - {warp_point}'
            locations_by_region_and_sanity[SanityType.WARP][condition]["Warp Points"].add(ap_location_name)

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
                        # print(f'{condition} - {skill_region}')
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
        # generate entrances.json
        if generate_entrances_json:
            with open("generated/entrances.json", "w+") as entrances_json:
                entrance_dict = {}
                for map_id, location in location_dict.items():
                    if "map_changes" in location:
                        for map_change in location["map_changes"]:
                            dest_name: str = location_dict[f'{AreaType(int(map_change["dest_area_type"]))}{map_change["dest_stage"]}']["name"]

                            # if location.name == dest_name:
                            #     continue

                            source_var_name = regions_to_var_names[location["name"]]
                            dest_var_name = regions_to_var_names[dest_name]

                            if source_var_name not in entrance_dict:
                                entrance_dict[source_var_name] = {}
                            entrance_dict[source_var_name][dest_var_name] = {}

                for condition, regions in regions_by_sanity[SanityType.WARP].items():
                    drill_machine_name = regions_to_var_names["Drill Machine - Cockpit"]
                    if drill_machine_name not in entrance_dict:
                        entrance_dict[drill_machine_name] = {}
                    for region in regions:
                        region_name = regions_to_var_names[region]
                        entrance_dict[drill_machine_name][region_name] = { "condition" : condition }

                for condition, regions in regions_by_sanity[SanityType.SKILL].items():
                    lot_wilderness_name = regions_to_var_names["Lot Wilderness - East"]
                    if lot_wilderness_name not in entrance_dict:
                        entrance_dict[lot_wilderness_name] = {}
                    for region in regions:
                        region_name = regions_to_var_names[region]
                        entrance_dict[lot_wilderness_name][region_name] = { "condition" : condition }

                json.dump(entrance_dict, entrances_json, indent=4)

                # entrance_map_ap_regions_only: dict[str, set[str]] = {}
                # for source, dest_list in entrance_dict.items():
                #     if source in regions_to_var_names:
                #         if source not in entrance_map_ap_regions_only:
                #             entrance_map_ap_regions_only[source] = set()
                #     else:
                #         continue

                #     for dest in dest_list:
                #         if dest in regions_to_var_names:
                #             entrance_map_ap_regions_only[source].add(dest)
                #         else:
                #             visited: set[str] = set()
                #             unvisited: set[str] = {dest}
                #             while len(unvisited) > 0:
                #                 add: set[str] = set()
                #                 remove: set[str] = set()
                #                 for dest in unvisited:
                #                     visited.add(dest)

                #                     if dest in regions_to_var_names:
                #                         entrance_map_ap_regions_only[source].add(dest)
                #                     else:
                #                         add.update(entrance_dict[dest])

                #                     remove.add(dest)
                                    
                #                 unvisited.update(add)
                #                 unvisited.difference_update(remove)
                #                 unvisited.difference_update(visited)


                # for region_name in regions_to_var_names:
                #     if region_name not in entrance_map_ap_regions_only:
                #         entrance_map_ap_regions_only[region_name] = set()

                # entrances_json.write("{\n")
                # first = True
                # for source, dest_list in entrance_map_ap_regions_only.items():
                #     entrances_json.write(f'{",\n" if not first else ""}    "{regions_to_var_names[source]}" : {{\n')
                #     first = True
                #     if len(dest_list) == 0:
                #         entrances_json.write(f'        "MISSING ENTRANCES" : {{}}')
                #     for dest in dest_list:
                #         entrances_json.write(f'{",\n" if not first else ""}        "{regions_to_var_names[dest]}" : {{}}')
                #         first = False
                #     entrances_json.write("\n    }")
                #     first = False
                # entrances_json.write("\n}")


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
                        # chestsanity regions are always required
                        if sanity_type != SanityType.CHEST:
                            indentation = 8
                            regions_py.write(f'    if {option_condition}:\n')
                        else:
                            indentation = 4

                        for region_name in regions_for_option:
                            regions_py.write(f'{" "*indentation}regions.add(Region("{region_name}", world.player, world.multiworld))\n')

            if "def connect_regions" in line:
                for sanity_type, sanity_name in sanity_names.items():
                    for option_condition, regions_for_option in regions_by_sanity[sanity_type].items():
                        # chestsanity regions are always required
                        if sanity_type != SanityType.CHEST:
                            indentation = 8
                            regions_py.write(f'    if {option_condition}:\n')
                        else:
                            indentation = 4

                        for region_name in regions:
                            if region_name in regions_for_option:
                                regions_py.write(f'{" "*indentation}{regions_to_var_names[region_name]} = world.get_region("{region_name}")\n')
                        regions_py.write("\n")
                        # for region_abbr, entrance_list in entrance_dict.items():
                conditional_connections: dict[frozenset[str], set[tuple[str, str]]] = {}
                for sanity_type, sanity_name in sanity_names.items():
                    for option_condition, regions_for_option in regions_by_sanity[sanity_type].items():
                        for region_name in regions_for_option:
                            region_var = regions_to_var_names[region_name] 

                            # regions_py.write(f'{" "*indentation}# {region_name}\n')
                            if region_var not in entrance_dict:
                                continue

                            for dest_var, rules in entrance_dict[region_var].items():
                                dest_name = regions_to_var_names.inv[dest_var] 

                                if "condition" in rules:
                                    dest_condition = rules["condition"]
                                else:
                                    dest_condition = None

                                if sanity_type != SanityType.CHEST and option_condition:
                                    if dest_condition:
                                        key = frozenset([option_condition, dest_condition])
                                    else:
                                        key = frozenset([option_condition])
                                elif dest_condition:
                                    key = frozenset([dest_condition])
                                else:
                                    regions_py.write(f'    {region_var}.connect({dest_var}, "{region_name} to {dest_name}")\n')
                                    continue

                                if key not in conditional_connections:
                                    conditional_connections[key] = set()
                                conditional_connections[key].add((region_name, dest_name))

                            regions_py.write("\n")

                for conditions, connections in conditional_connections.items():
                    condition = " and ".join(conditions)
                    regions_py.write(f'\n    if {condition}:\n')
                    for connection in connections:
                        source_var = regions_to_var_names[connection[0]]
                        dest_var = regions_to_var_names[connection[1]]
                        regions_py.write(f'        {source_var}.connect({dest_var}, "{connection[0]} to {connection[1]}")\n')

        # generate locations.py
        for line in locations_templ:
            if "pass" not in line:
                locations_py.write(line)

            if "LOCATION_NAME_TO_ID = {" in line:
                id = 1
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
                id = 1
                items = sorted(item_set)
                items.insert(0, "Nothing")  # Nothings are filler
                for item in items:
                    items_py.write(f'    "{item}" : {id},\n')
                    id += 1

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

def create_var_name(ap_region_name, prefix=""):
    return f'{prefix}_' + "_".join([s for s in ["".join([l if l in string.ascii_letters+string.digits else "" for l in s]) for s in ap_region_name.split(" ")] if len(s) > 0]).lower()


def get_ap_region_name(locations, t_location_id, t_map_id):
    ap_region_name = None

    if t_location_id == "world":                # World Map
        ap_region_name = "World Map"
    # elif t_location_id == "dg25_03":            # Sea Cube Level 3
    #     ap_region_name = "Sea Cube - Level 3" 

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