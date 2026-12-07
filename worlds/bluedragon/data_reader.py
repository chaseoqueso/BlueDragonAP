import json
import sys
import re

if __name__ == "__main__":
    sys.path.append('../..')

from BaseClasses import Item, ItemClassification

def generate_files():
    with open("data/Treasure.json", "r", encoding="utf-8") as t_file,\
      open("data/Locations.json", "r", encoding="utf-8") as l_file,\
      open("data/Items.json", "r", encoding="utf-8") as i_file,\
      open("items_template.py", "r") as items_templ,\
      open("locations_template.py", "r") as locations_templ,\
      open("regions_template.py", "r") as regions_templ,\
      open("items.py", "w") as items_py,\
      open("locations.py", "w") as locations_py,\
      open("regions.py", "w") as regions_py,\
      open("id_table.json", "w") as id_table_json:
        regions_with_chest_count : dict[str, int] = {}

        location_name_to_id : dict[str, int] = {}
        location_counter = 1
        locations_by_region : dict[str, list[str]] = {}

        item_name_to_id : dict[str, int] = {}
        item_counter = 1
        item_quantities : dict[str, int] = {}
        default_item_classifications : dict[str, str] = {}

        treasures = json.load(t_file)
        locations = json.load(l_file)
        items = json.load(i_file)

        id_table : dict[str, int] = {}

        for treasure in treasures["rows"]:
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
                    t_item = items["rows"][str(t_item_id)]
                    t_item_name = t_item["name"]

                ap_item_name = f"{t_item_name}{f" x {t_qty}" if t_qty>1 else ""}"


                # Generate the region name for this treasure
                ap_region_name = None

                if t_location_id == "world":                # World Map
                    ap_region_name = "World Map"
                elif t_location_id == "dg25_03":            # Sea Cube Level 3
                    ap_region_name = "Sea Cube - Level 3" 

                if ap_region_name == None and "rooms" in locations["rows"][t_location_id]:
                    for room in locations["rows"][t_location_id]["rooms"]:
                        if room["id"] == t_map_id and "name" in room:
                            if t_location_id == "bi47":         # Jibral Inn
                                ap_region_name = f"Jibral Castle Town - {room["name"]}"
                            else:
                                ap_region_name = f"{locations["rows"][t_location_id]["name"]} - {room["name"]}"
                            break

                if ap_region_name == None and "maps" in locations["rows"][t_location_id]:
                    for map in locations["rows"][t_location_id]["maps"]:
                        if map["id"] == t_map_id:
                            if "name" in map:
                                ap_region_name = map["name"]
                            break

                if ap_region_name == None:
                    ap_region_name = f"Missing Region {t_location_id} - {t_map_id}"
                    print(f"Missing: {t_location_id} - {t_map_id}:")

                # Add the region if it didn't exist or increment the number of chests found in that region already
                if ap_region_name not in regions_with_chest_count:
                    regions_with_chest_count[ap_region_name] = 1
                else:
                    regions_with_chest_count[ap_region_name] += 1

                # Generate the correct location name
                if t_location_id == "world":
                    location_name = f"\"World Map Chest ID #{treasure["entry"]}\""
                else:
                    location_name = f"\"{ap_region_name} Chest #{regions_with_chest_count[ap_region_name]}\""

                # Add the location to the id dict and the id_table
                location_name_to_id[location_name] = location_counter
                id_table[f"{t_map_id}_{treasure["entry"]}"] = location_counter
                location_counter += 1

                # Add the location to the region dict
                if ap_region_name not in locations_by_region:
                    locations_by_region[ap_region_name] = []
                locations_by_region[ap_region_name].append(location_name)

                # Add the item to the id dict if not present, or increment the number of copies of the item
                if ap_item_name in item_name_to_id:
                    item_quantities[ap_item_name] += 1
                else:
                    default_item_classifications[ap_item_name] = "ItemClassification.useful"
                    item_name_to_id[ap_item_name] = item_counter
                    item_counter += 1
                    item_quantities[ap_item_name] = 1

        # generate regions.py
        region_var_names : dict[str, str] = {}
        for line in regions_templ:
            regions_py.write(line)
            if "def create_all_regions" in line:
                for region, _ in regions_with_chest_count.items():
                    var_name = "_".join([re.sub(r"[^a-zA-Z0-9]", "", s) for s in region.split(" ") if s != "-"]).lower()
                    region_var_names[region] = var_name
                    regions_py.write(f"    {var_name} = Region(\"{region}\", world.player, world.multiworld)\n")

                regions_py.write("\n    regions = [\n")
                for _, var_name in region_var_names.items():
                    regions_py.write(f"        {var_name},\n")
                regions_py.write("    ]\n")

            if "def connect_regions" in line:
                for region_name, var_name in region_var_names.items():
                    locations_py.write(f"    {var_name} = world.get_region(\"{region_name}\")\n")


        # generate locations.py
        for line in locations_templ:
            if "pass" not in line:
                locations_py.write(line)
            if "LOCATION_NAME_TO_ID = {" in line:
                for location, id in location_name_to_id.items():
                    locations_py.write(f"    {location} : {id},\n")
            if "def create_regular_locations" in line:
                for region_name, var_name in region_var_names.items():
                    locations_py.write(f"    {var_name} = world.get_region(\"{region_name}\")\n")
                for region, locations in locations_by_region.items():
                    var_name = region_var_names[region]
                    locations_py.write(f"    {var_name}.add_locations(get_location_names_with_ids([\n")
                    for location in locations:
                        locations_py.write(f"        {location},\n")
                    locations_py.write(f"    ]))\n")



        # generate items.py
        for line in items_templ:
            items_py.write(line)
            if "ITEM_NAME_TO_ID = {" in line:
                for item, id in item_name_to_id.items():
                    items_py.write(f"    \"{item}\" : {id},\n")

            if "DEFAULT_ITEM_CLASSIFICATIONS = {" in line:
                for item, classification in default_item_classifications.items():
                    items_py.write(f"    \"{item}\" : {classification},\n")

            if "itempool: list[Item] = [" in line:
                for item, _ in item_name_to_id.items():
                    for _ in range(item_quantities[item]):
                        items_py.write(f"        world.create_item(\"{item}\"),\n")

        # generate id_table.json
        id_table_json.write("{\n")
        for ingame_id, ap_id in id_table.items():
            id_table_json.write(f"\t\"{ingame_id}\": {ap_id},\n")
        id_table_json.write("}")

if __name__ == "__main__":
    generate_files()