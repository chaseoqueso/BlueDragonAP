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
      open("regions.py", "w") as regions_py:
        region_list : list[str] = []

        location_name_to_id : dict[str, int] = {}
        location_counter = 1

        item_name_to_id : dict[str, int] = {}
        item_counter = 1
        item_quantities : dict[str, int] = {}
        default_item_classifications : dict[str, ItemClassification] = {}

        treasures = json.load(t_file)
        locations = json.load(l_file)
        items = json.load(i_file)

        for treasure in treasures["rows"]:
            if treasure["kind"] == "chest":
                t_region_id = treasure["location"]
                t_map_id = treasure["map"]
                t_qty = treasure["qty"]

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

                ap_item_name = f"{t_item_name}{f" x{t_qty}" if t_qty>1 else ""}"

                ap_region_name = "Missing Region"
                if "rooms" in locations["rows"][t_region_id]:
                    for room in locations["rows"][t_region_id]["rooms"]:
                        if room["map"] == t_map_id and "name" in room:
                            ap_region_name = f"{locations["rows"][t_region_id]["name"]} - {room["name"]}"
                            break
                else:
                    for map in locations["rows"][t_region_id]["maps"]:
                        if map["id"] == t_map_id:
                            ap_region_name = map["name"]
                            break

                if ap_region_name not in region_list:
                    region_list.append(ap_region_name)

                location_name_to_id[f"\"{ap_region_name} Chest Containing {ap_item_name}\""] = location_counter
                location_counter += 1

                if ap_item_name in item_name_to_id:
                    item_quantities[ap_item_name] += 1
                else:
                    default_item_classifications[ap_item_name] = "ItemClassification.useful"
                    item_name_to_id[ap_item_name] = item_counter
                    item_counter += 1
                    item_quantities[ap_item_name] = 1

        # generate regions.py
        for line in regions_templ:
            regions_py.write(line)
            if "def create_all_regions" in line:
                var_names = []
                for region in region_list:
                    var_name = "_".join([re.sub(r"[^a-zA-Z0-9]", "", s) for s in region.split(" ") if s != "-"]).lower()
                    var_names.append(var_name)
                    regions_py.write(f"    {var_name} = Region(\"{region}\", world.player, world.multiworld)\n")

                regions_py.write("\n    regions = [\n")
                for var_name in var_names:
                    regions_py.write(f"        {var_name},\n")
                regions_py.write("    ]\n")

        # generate locations.py
        for line in locations_templ:
            locations_py.write(line)
            if "LOCATION_NAME_TO_ID = {" in line:
                for location, id in location_name_to_id.items():
                    locations_py.write(f"    {location} : {id},\n")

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


if __name__ == "__main__":
    generate_files()