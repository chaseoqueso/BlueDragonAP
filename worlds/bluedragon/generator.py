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
      open("entrance_mappings.json", "r") as entrance_json,\
      open("chest_names.json", "r") as chest_json,\
      open("items_template.py", "r") as items_templ,\
      open("locations_template.py", "r") as locations_templ,\
      open("regions_template.py", "r") as regions_templ,\
      open("items.py", "w") as items_py,\
      open("locations.py", "w") as locations_py,\
      open("regions.py", "w") as regions_py,\
      open("id_table.json", "w") as chest_table_json:
        regions_by_sanity : dict[SanityType, set[str]] = {}
        # regions_with_chest_count : dict[str, int] = {}

        locations_by_region_and_sanity : dict[SanityType, dict[str, set[str]]] = {}

        item_name_to_id : dict[str, int] = {}
        item_counter = 1
        item_quantities_by_sanity : dict[SanityType, dict[str, int]] = {}
        default_item_classifications : dict[str, str] = {}

        treasures_json = json.load(t_file)
        locations_json = json.load(l_file)
        items_json = json.load(i_file)
        entrances_json = json.load(entrance_json)
        chest_names_json = json.load(chest_json)

        chest_loc_table : bidict[str, str] = bidict()
        chest_id_table : dict[str, int] = {}
        regions_to_var_names : bidict[str, str] = bidict()

        for treasure in treasures_json["rows"]:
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
                    t_item = items_json["rows"][str(t_item_id)]
                    t_item_name = t_item["name"]

                ap_item_name = f'{t_item_name}{f' x {t_qty}' if t_qty>1 else ''}'


                # Generate the region name for this treasure
                ap_region_name = get_ap_region_name(locations_json, t_location_id, t_map_id)

                if ap_region_name == None:
                    ap_region_name = f'Missing Region {t_location_id} - {t_map_id}'
                    print(f'Missing: {t_location_id} - {t_map_id}:')

                # Add the region if it didn't exist or increment the number of chests found in that region already
                if SanityType.CHEST not in regions_by_sanity:
                    regions_by_sanity[SanityType.CHEST] = set()

                if ap_region_name not in regions_by_sanity[SanityType.CHEST]:
                    regions_by_sanity[SanityType.CHEST].add(ap_region_name)
                    # regions_with_chest_count[ap_region_name] = 1
                    var_name = "".join(["_" if s == "-" else s if s[0] in "1234567890" else s[0] for s in ap_region_name.split(" ")]).lower()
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

                if var_name in chest_names_json and str(chest_id) in chest_names_json[var_name]:
                    chest_name = chest_names_json[var_name][str(chest_id)]
                else:
                    chest_name = f'Chest ID #{chest_id}'

                location_name = f'{base_location_str} {chest_name}'

                # Add the location to the region dict
                if SanityType.CHEST not in locations_by_region_and_sanity:
                    locations_by_region_and_sanity[SanityType.CHEST] = {}

                if ap_region_name not in locations_by_region_and_sanity[SanityType.CHEST]:
                    locations_by_region_and_sanity[SanityType.CHEST][ap_region_name] = set()

                if location_name not in locations_by_region_and_sanity[SanityType.CHEST][ap_region_name]:
                    locations_by_region_and_sanity[SanityType.CHEST][ap_region_name].add(location_name)
                    chest_loc_table[f'{t_map_id}_{treasure["entry"]}'] = location_name

                # Add the item to the id dict if not present, or increment the number of copies of the item
                if SanityType.CHEST not in item_quantities_by_sanity:
                    item_quantities_by_sanity[SanityType.CHEST] = {}

                if ap_item_name in item_name_to_id:
                    item_quantities_by_sanity[SanityType.CHEST][ap_item_name] += 1
                else:
                    default_item_classifications[ap_item_name] = "ItemClassification.useful"
                    item_name_to_id[ap_item_name] = item_counter
                    item_counter += 1
                    item_quantities_by_sanity[SanityType.CHEST][ap_item_name] = 1


        # generate regions.py
        for line in regions_templ:
            if "pass" not in line:
                regions_py.write(line)
            if "REGION_ABBREVIATIONS" in line:
                for region_name, var_name in regions_to_var_names.items():
                    regions_py.write(f'    "{var_name}" : "{region_name}",\n')

            if "if world.options.chestsanity:" in line:
                for region_name in regions_by_sanity[SanityType.CHEST]:
                    regions_py.write(f'        regions.add(Region("{region_name}", world.player, world.multiworld))\n')

            if "def connect_regions" in line:
                for region_name, var_name in regions_to_var_names.items():
                    regions_py.write(f'    {var_name} = world.get_region("{region_name}")\n')
                regions_py.write("\n")
                for region_abbr, entrance_list in entrances_json.items():
                    regions_py.write(f'    # {regions_to_var_names.inv[region_abbr]}\n')
                    for dest_abbr, rules in entrance_list.items():
                        one_way = "one-way" in rules
                        regions_py.write(f'    {region_abbr}.connect({dest_abbr}, "{regions_to_var_names.inv[region_abbr]} to {regions_to_var_names.inv[dest_abbr]}") {"\t# One-Way" if one_way else ""}\n')
                        if not one_way:
                            regions_py.write(f'    {dest_abbr}.connect({region_abbr}, "{regions_to_var_names.inv[dest_abbr]} to {regions_to_var_names.inv[region_abbr]}")\n')
                    regions_py.write("\n")
                


        # generate locations.py
        for line in locations_templ:
            if "pass" not in line:
                locations_py.write(line)
            if "LOCATION_NAME_TO_ID = {" in line:
                id = 0
                for sanity, regions in locations_by_region_and_sanity.items():
                    locations_py.write(f'    # {sanity}\n')
                    for region, locations in regions.items():
                        locations_py.write(f'    # {region}\n')
                        for location in locations:
                            locations_py.write(f'    "{location}" : {id},\n')
                            chest_id_table[chest_loc_table.inv[location]] = id
                            id += 1

            if "def create_regular_locations" in line:
                for region_name, var_name in regions_to_var_names.items():
                    locations_py.write(f'    {var_name} = world.get_region("{region_name}")\n')

            if "if world.options.chestsanity:" in line:
                for region, location_list in locations_by_region_and_sanity[SanityType.CHEST].items():
                    var_name = regions_to_var_names[region]
                    locations_py.write(f'        {var_name}.add_locations(get_location_names_with_ids([\n')
                    for location in location_list:
                        locations_py.write(f'             "{location}",\n')
                    locations_py.write(f'        ]))\n')


        # generate items.py
        for line in items_templ:
            if "pass" not in line:
                items_py.write(line)

            if "ITEM_NAME_TO_ID = {" in line:
                for item, id in item_name_to_id.items():
                    items_py.write(f'    "{item}" : {id},\n')

            if "DEFAULT_ITEM_CLASSIFICATIONS = {" in line:
                for item, classification in default_item_classifications.items():
                    items_py.write(f'    "{item}" : {classification},\n')

            if "if world.options.chestsanity:" in line:
                for item, qty in item_quantities_by_sanity[SanityType.CHEST].items():
                    for _ in range(qty):
                        items_py.write(f'        itempool.append(world.create_item("{item}"))\n')


        # generate id_table.json
        chest_table_json.write("{\n")
        first = True
        for ingame_id, ap_id in chest_id_table.items():
            chest_table_json.write(f'{",\n" if not first else ""}\t"{ingame_id}": {ap_id}')
            first = False
        chest_table_json.write("\n}")

        if GENERATE_ENTRANCE_MAPPINGS:
            with open("warp_map.json", "w") as warp_map_json:
                warp_map: dict[str, set[str]] = {}
                for location_id, loc_dict in locations_json["rows"].items():
                    if "maps" not in loc_dict:
                        print(f'No Maps: {loc_dict["name"] if "name" in loc_dict else location_id}')
                        continue

                    map_id = loc_dict["maps"][0]["id"]
                    name = get_ap_region_name(locations_json, location_id, map_id)
                    if name == None:
                        print(f'Missing Location: {location_id}')
                        continue

                    if "warps" in loc_dict:
                        for warp in loc_dict["warps"]:
                            if "map" in warp and "name" in warp:
                                warp_name = get_ap_region_name(locations_json, location_id, warp["map"])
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


                for region in regions_to_var_names:
                    if region not in warp_map_ap_regions_only:
                        warp_map_ap_regions_only[region] = set()

                warp_map_json.write("{\n")
                first = True
                for source, dest_list in warp_map_ap_regions_only.items():
                    warp_map_json.write(f'{",\n" if not first else ""}    "{regions_to_var_names[source]}" : {{\n')
                    first = False
                    inner_first = True
                    if len(dest_list) == 0:
                        warp_map_json.write(f'        "MISSING ENTRANCES" : []')
                    for dest in dest_list:
                        warp_map_json.write(f'{",\n" if not inner_first else ""}        "{regions_to_var_names[dest]}" : []')
                        inner_first = False
                    warp_map_json.write("\n    }")
                warp_map_json.write("\n}")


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