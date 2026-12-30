import os
import regex
import json
import string
import mmap

from collections import deque
from enum import Enum
from pybmp import BMP
from csv import DictReader
from math import floor

WORLD_SIZE: tuple[int, int] = (12000, 12000)

class IntStrEnum(Enum):
    _string_: str
    def __new__(cls, ivalue: int, svalue: str):
        self = object.__new__(cls)
        self._value_ = ivalue
        self._string_ = svalue
        self._add_value_alias_(svalue)
        return self

    def __str__(self) -> str:
        return self._string_

class AreaType(IntStrEnum):
    TOWN = 1, "bg"
    INDOOR = 2, "bi"
    DUNGEON = 3, "dg"
    WORLD = 4, "wd"
    CUBE = 5, "wc"

class BarrierType(Enum):
    NONE = 0
    BLUE = 1
    RED = 2
    GREEN = 3
    WHITE = 4
    BLACK = 5

class ChestType(Enum):
    ITEM = 0
    GOLD = 1
    MEDALS = 2    

class MapChange:
    dest_area_type: AreaType
    dest_stage: int
    dest_entry_point: int

    def __init__(self, dest_area_type: AreaType, dest_stage_id: int, dest_entry_point_id: int) -> None:
        self.dest_area_type = dest_area_type
        self.dest_stage = dest_stage_id
        self.dest_entry_point = dest_entry_point_id

    def __eq__(self, other):
        if isinstance(other, MapChange):
            return ((self.dest_area_type == other.dest_area_type) and 
                    (self.dest_stage == other.dest_stage) and
                    (self.dest_entry_point == other.dest_entry_point))
        else:
            return False
        
    def __ne__(self, other):
        return (not self.__eq__(other))

    def __repr__(self) -> str:
        return f'MapChange({self.dest_area_type}, {self.dest_stage}, {self.dest_entry_point})'

    def __hash__(self) -> int:
        return hash(self.__repr__())

class EntryPoint:
    id: int
    position: tuple[float, float, float]

    def __init__(self, id: int, position: tuple[float, float, float]) -> None:
        self.id = id
        self.position = position

class Chest:
    id: int
    chest_type: ChestType
    item_id: int
    item_qty: int
    barrier: BarrierType

    def __init__(self, id:int, type:ChestType, item_id:int, item_qty:int, barrier=BarrierType.NONE) -> None:
        self.id = id
        self.chest_type = type
        self.item_id = item_id
        self.barrier = barrier
        self.item_qty = item_qty

class Location:
    name: str
    id: int
    area_type: AreaType
    map_changes: set[MapChange]
    entry_points: dict[int, EntryPoint]
    chests: list[Chest]
    name_prefix: str|None = None

    def __init__(self, name: str, id: int, area_type: AreaType) -> None:
        self.name = name
        self.id = id
        self.area_type = area_type
        self.map_changes = set()
        self.entry_points = {}
        self.chests = []

    def get_loc_name(self) -> str:
        prefix = f'{self.name_prefix} ' if self.name_prefix != None else ""
        return f'{prefix}{self.name}'

area_world: BMP
area_world_bytes: bytes
world_connections: dict[int, list[int]] = {}
area_names: dict[AreaType, dict[int, str]] = {}
location_map: dict[tuple[AreaType, int], Location] = {}
chest_lookup: dict[int, tuple[ChestType, int, int]] = {}

def get_area_id_for_point(world_x: float, world_z: float) -> int:
    if len(area_names) == 0:
        read_area_names()
        
    x = floor((world_x + WORLD_SIZE[0]/2) * area_world.width/WORLD_SIZE[0])
    y = floor((world_z + WORLD_SIZE[1]/2) * area_world.height/WORLD_SIZE[1])
    return area_world_bytes[y * area_world.width + x]

def get_area_name_for_point(world_x: float, world_z: float) -> str:
    return area_names[AreaType.WORLD][get_area_id_for_point(world_x, world_z)]

def generate_location_data() -> None:
    if len(area_names) == 0:
        read_area_names()

    if len(world_connections) == 0:
        generate_world_connections()

    if len(chest_lookup) == 0:
        read_chest_data()

    wd_map_changes: dict[int, set[tuple[AreaType, int]]] = {}
    for (root, dirs, files) in os.walk("data/script"):
        for file in files:
            if not file.endswith(".bdsl"):
                continue

            re_groups = regex.match("sc0([1-5])_([0-9]{2})([0-9]{2})_([0-9]{2}).bdsl", file)
            if re_groups == None:
                print(f"No pattern match on {file}.")
                continue

            area_type: AreaType = AreaType(int(re_groups.group(1)))
            id = int(re_groups.group(2) + re_groups.group(3) + re_groups.group(4))

            if area_type not in area_names:
                print(f"No names for {area_type}")
                continue

            loc: Location|None = None
            if area_type == AreaType.WORLD:
                for map_id, name in area_names[area_type].items():
                    location = Location(name, map_id, area_type)
                    location.name_prefix = "World -"
                    location_map[(area_type, map_id)] = location
                area_names[area_type] = {}
            else:
                if id in area_names[area_type]:
                    name = area_names[area_type].pop(id)
                else:
                    name = f"{area_type}{id}"
                    print(f"No name for {name}")

                loc = Location(name, id, area_type)
                location_map[(area_type, id)] = loc

            with open(f"{root}/{"/".join(dirs)}/{file}", "r", encoding="utf-8") as scene:
                scene_str = scene.read()

                # Chest
                matches = regex.finditer("^link\\b(?:(?!^\\}).)*?position = \\((-?\\d+(?:\\.\\d+)?(?:E-?\\d+)?), ((?1)), ((?1))\\)(?:(?!^\\}).)*?quest_patch\\(quest=(\\d+)\\)(?:(?!^\\}).)*?give_item\\((?:(?!^\\}).)*^\\}", scene_str, regex.RegexFlag.M|regex.RegexFlag.S)
                for re_groups in matches:
                    position = (float(re_groups.group(1)), float(re_groups.group(2)), float(re_groups.group(3)))
                    chest_id = int(re_groups.group(4))
                    if area_type == AreaType.WORLD or loc == None:
                        loc = location_map[(AreaType.WORLD, get_area_id_for_point(position[0], position[2]))]

                    chest_type, item_id, item_qty = chest_lookup[chest_id]
                    loc.chests.append(Chest(
                        chest_id,
                        chest_type,
                        item_id,
                        item_qty
                    ))
                    chest_id = None


                # Entry Point
                matches = regex.finditer("warp\\s.*?id=(\\d+) {.*?position = \\((-?\\d+(?:\\.\\d+)?(?:E-?\\d+)?), ((?2)), ((?2))\\)", scene_str, regex.RegexFlag.M|regex.RegexFlag.S)
                for re_groups in matches:
                    entry_point_id = int(re_groups.group(1))
                    position = (float(re_groups.group(2)), float(re_groups.group(3)), float(re_groups.group(4)))
                    if area_type == AreaType.WORLD or loc == None:
                        loc = location_map[(AreaType.WORLD, get_area_id_for_point(position[0], position[2]))]

                    # Need to update MapChange for this entry point to use correct map ID
                    if entry_point_id in wd_map_changes:
                        for loc_id in wd_map_changes[entry_point_id]:
                            entry_loc = location_map[loc_id]
                            for map_change in entry_loc.map_changes:
                                if map_change.dest_area_type == AreaType.WORLD and map_change.dest_entry_point == entry_point_id:
                                    # print(f'Updated world MapChange {entry_loc.area_type}{entry_loc.id} - "{entry_loc.name}" from {map_change.dest_stage} to map ID {loc.id} - "{loc.name}"')
                                    map_change.dest_stage = loc.id
                                    break

                    loc.entry_points[entry_point_id] = EntryPoint(entry_point_id, position)


                # Map Change
                matches = regex.finditer("position = \\((-?\\d+(?:\\.\\d+)?(?:E-?\\d+)?), ((?1)), ((?1))\\)(?:(?!position = |^\\}).)*?map_change\\(area_type=([1-5]), stage=(\\d+)[^)]*?entry_point=(\\d+)", scene_str, regex.RegexFlag.M|regex.RegexFlag.S)
                for re_groups in matches:
                    position = (float(re_groups.group(1)), float(re_groups.group(2)), float(re_groups.group(3)))
                    map_change = MapChange(AreaType(int(re_groups.group(4))), int(re_groups.group(5)), int(re_groups.group(6)))

                    if area_type == AreaType.WORLD or loc == None:
                        loc = location_map[(AreaType.WORLD, get_area_id_for_point(position[0], position[2]))]
                        # print(f'Map Change from {area_type}{loc.id} - "{loc.name}" to {map_change.dest_area_type}{map_change.dest_stage} - "{location_map[(map_change.dest_area_type, map_change.dest_stage)].name}" (entry point {map_change.dest_entry_point})')

                    if map_change.dest_area_type == AreaType.WORLD:
                        # Need to update MapChange for this entry point to use correct map ID on world map
                        # print(f'Map Change from {area_type}{id} - "{loc.name}" to world (entry point {map_change.dest_entry_point})')
                        if map_change.dest_entry_point not in wd_map_changes:
                            wd_map_changes[map_change.dest_entry_point] = set()
                        wd_map_changes[map_change.dest_entry_point].add((area_type, id))

                    loc.map_changes.add(map_change)

    for source, dests in world_connections.items():
        source = int(source)
        loc_id = (AreaType.WORLD, source)
        if loc_id not in location_map:
            location_map[loc_id] = Location(area_names[AreaType.WORLD].pop(source), source, AreaType.WORLD)
        for dest in dests:
            location_map[loc_id].map_changes.add(MapChange(AreaType.WORLD, dest, -1))

    for area_type, d in area_names.items():
        for id, name in d.items():
            print(f'Unused area name: {area_type}{id} : "{name}"')

    location_names: dict[str, set[tuple[AreaType, int]]] = {}
    traversed: set[tuple[AreaType, int]] = set()
    to_traverse: set[tuple[AreaType, int]] = set()
    queue: deque[tuple[AreaType, int]] = deque()

    queue.append((AreaType.TOWN, 4101))
    to_traverse.add((AreaType.TOWN, 4101))

    while len(queue) > 0:
        loc_id = queue.pop()

        to_traverse.remove(loc_id)
        traversed.add(loc_id)

        loc = location_map[loc_id]
        # print(f'Visiting {loc_id[0]}{loc_id[1]} - "{loc.name}"')

        for map_change in loc.map_changes:
            dest_loc_id = (map_change.dest_area_type, map_change.dest_stage)
            if dest_loc_id not in traversed and dest_loc_id not in to_traverse:
                # print(f'Adding {loc_id[0]}{loc_id[1]} - "{location_map[loc_id].name}" (from {loc.area_type}{loc.id} - "{loc.name}")')
                queue.append(dest_loc_id)
                to_traverse.add(dest_loc_id)

            if loc.area_type == AreaType.INDOOR and loc.name_prefix == None:
                if map_change.dest_area_type != AreaType.INDOOR:
                    loc.name_prefix = location_map[dest_loc_id].name
                elif location_map[dest_loc_id].name_prefix != None:
                    loc.name_prefix = location_map[dest_loc_id].name_prefix

        if loc.get_loc_name() in location_names:
            location_names[loc.get_loc_name()].add(loc_id)
        else:
            location_names[loc.get_loc_name()] = {loc_id}

    for name, loc_ids in location_names.items():
        if len(loc_ids) > 1:
            print(f'Duplicated location name "{name}"')
            for loc_id in loc_ids:
                print(f' - {loc_id[0]}{loc_id[1]}')

    with open("generated/location_data.json", "w+") as f:
        f.write("{")
        first = True
        for (area_type, id), location in location_map.items():
            if (area_type, id) not in traversed:
                print(f'Unreachable area: {area_type}{id} - "{location.name}"')
                continue

            if not first:
                f.write(",")
            f.write(f'\n    "{area_type}{id}" : {{\n')
            f.write(f'        "name" : "{location.get_loc_name()}",\n')
            f.write(f'        "id" : {location.id},\n')
            f.write(f'        "area_type" : {location.area_type.value}')
            if len(location.map_changes) > 0:
                f.write(f',\n        "map_changes" : [')
                first = True
                for map_change in location.map_changes:
                    if not first:
                        f.write(",")
                    first = False

                    f.write(f'\n            {{\n')
                    f.write(f'                "dest_area_type" : {map_change.dest_area_type.value},\n')
                    f.write(f'                "dest_stage" : {map_change.dest_stage},\n')
                    f.write(f'                "dest_entry_point" : {map_change.dest_entry_point}\n')
                    f.write(f'            }}')
                f.write("\n        ]")
            if len(location.entry_points) > 0:
                f.write(f',\n        "entry_points" : [')
                first = True
                for id, entry_point in location.entry_points.items():
                    if not first:
                        f.write(",")
                    first = False

                    f.write(f'\n            {{\n')
                    f.write(f'                "id" : {id},\n')
                    f.write(f'                "position" : {list(entry_point.position)}\n')
                    f.write(f'            }}')
                f.write("\n        ]")
            if len(location.chests) > 0:
                f.write(f',\n        "chests" : [')
                first = True
                for chest in location.chests:
                    if not first:
                        f.write(",")
                    first = False

                    f.write(f'\n            {{\n')
                    f.write(f'                "id" : {chest.id},\n')
                    f.write(f'                "type" : {chest.chest_type.value},\n')
                    f.write(f'                "item_id" : {chest.item_id},\n')
                    f.write(f'                "item_qty" : {chest.item_qty}\n')
                    if chest.barrier != BarrierType.NONE:
                        f.write(f',\n                "barrier_type" : {chest.barrier.value}\n')
                    f.write(f'            }}')
                f.write("\n        ]")
            f.write("\n    }")
            first = False
        f.write("\n}")

def generate_world_connections(force_generate: bool = False) -> None:
    global world_connections

    if len(area_names) == 0:
        read_area_names()

    if os.path.isfile("world_connections.json") and not force_generate:
        with open("world_connections.json", "r") as wcon:
            world_connections = json.load(wcon)
    else:
        for id, name in area_names[AreaType.WORLD].items():
            world_connections[id] = []

        for x in range(area_world.width):
            for y in range(area_world.height):
                source = area_world_bytes[y * area_world.width + x]
                for dx, dy in ((1,0), (0,1), (-1,0), (0,-1)):
                    if 0 <= x + dx < area_world.width and 0 <= y + dy < area_world.height:
                        dest = area_world_bytes[(y + dy) * area_world.width + (x + dx)]
                        if source != dest and dest not in world_connections[source]:
                            world_connections[source].append(dest)

        with open("generated/world_connections.json", "w+") as wcon:
            json.dump(world_connections, wcon, indent=4)

def read_area_names():
    global area_world, area_world_bytes, area_names

    area_world = BMP("data/area_world.bmp")
    area_world_bytes = area_world.to_indices()
    area_names = {}

    with open("data/namelist_map_us.u16", "r", encoding="utf-16") as namelist:
        namelist_reader = DictReader(namelist)
        map_id_field = namelist_reader.fieldnames[1] # type: ignore
        warp_id_field = namelist_reader.fieldnames[2] # type: ignore
        name_field = namelist_reader.fieldnames[3] # type: ignore
        for row in namelist_reader:
            re_groups = regex.match("(?|(?|(bg)|(dg)|(wc))([0-9]+)_([0-9]+)|(wd).*|(bi)([0-9]+)([a-zA-Z])([0-9]+))", row[map_id_field])
            if not re_groups:
                break

            # Towns
            if re_groups.group(1) == "bg":
                id = int(re_groups.group(2) + re_groups.group(3))
                if AreaType.TOWN not in area_names:
                    area_names[AreaType.TOWN] = {}
                if id not in area_names[AreaType.TOWN]:
                    area_names[AreaType.TOWN][id] = row[name_field].strip()

            # Dungeons
            if re_groups.group(1) == "dg":
                id = int(re_groups.group(2) + re_groups.group(3))
                if AreaType.DUNGEON not in area_names:
                    area_names[AreaType.DUNGEON] = {}
                if id not in area_names[AreaType.DUNGEON]:
                    area_names[AreaType.DUNGEON][id] = row[name_field].strip()

            # Indoor
            if re_groups.group(1) == "bi":
                id = int(re_groups.group(2) + f"{string.ascii_lowercase.index(re_groups.group(3)):02d}" + re_groups.group(4))
                if AreaType.INDOOR not in area_names:
                    area_names[AreaType.INDOOR] = {}
                if id not in area_names[AreaType.INDOOR]:
                    area_names[AreaType.INDOOR][id] = row[name_field].strip()

            # World
            if re_groups.group(1) == "wd":
                id = int(row[warp_id_field]) if row[warp_id_field] else None
                if id and id < 0:
                    if AreaType.WORLD not in area_names:
                        area_names[AreaType.WORLD] = {}
                    area_names[AreaType.WORLD][abs(id)] = row[name_field].strip()

            # Cube Worlds
            if re_groups.group(1) == "wc":
                id = int(re_groups.group(2) + re_groups.group(3))
                if AreaType.CUBE not in area_names:
                    area_names[AreaType.CUBE] = {}
                if id not in area_names[AreaType.CUBE]:
                    area_names[AreaType.CUBE][id] = row[name_field].strip()

    # print(area_names)

def read_chest_data() -> None:
    with open("data/item_set_table.csv", "r", encoding="cp932") as item_sets:
        item_reader = DictReader(item_sets)
        set_start_field = item_reader.fieldnames[0] #type: ignore
        chest_id_field = item_reader.fieldnames[1] #type: ignore
        item_id_field = item_reader.fieldnames[2] #type: ignore
        item_qty_field = item_reader.fieldnames[3] #type: ignore
        for row in item_reader:
            if row[set_start_field] != "1" and row[chest_id_field] != "":
                # print(row)
                if row[item_id_field] == "1000":
                    chest_type = ChestType.GOLD
                    item_id = 1000
                elif row[item_id_field] == "2000":
                    chest_type = ChestType.MEDALS
                    item_id = 2000
                else:
                    chest_type = ChestType.ITEM
                    re_groups = regex.match("ITM(\\d{3})", row[item_id_field])
                    if not re_groups:
                        print("ITM ID did not match pattern")
                        continue
                    item_id = int(re_groups.group(1))

                chest_lookup[int(row[chest_id_field])] = (chest_type, item_id, int(row[item_qty_field]))


if __name__ == "__main__":
    generate_world_connections()
    generate_location_data()