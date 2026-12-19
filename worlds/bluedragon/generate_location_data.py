import os
import regex
import json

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

class MapChange:
    dest_area_type: AreaType
    dest_stage: int
    dest_entry_point: int

    def __init__(self, dest_area_type: AreaType, dest_stage_id: int, dest_entry_point_id: int) -> None:
        self.dest_area_type = dest_area_type
        self.dest_stage = dest_stage_id
        self.dest_entry_point = dest_entry_point_id

class EntryPoint:
    id: int
    position: tuple[float, float, float]

    def __init__(self, id: int, position: tuple[float, float, float]) -> None:
        self.id = id
        self.position = position

class Chest:
    id: int
    item_id: int
    item_qty: int
    barrier: BarrierType

    def __init__(self, id:int, item_id:int, item_qty:int, barrier=BarrierType.NONE) -> None:
        self.id = id
        self.item_id = item_id
        self.barrier = barrier
        self.item_qty = item_qty

class Location:
    name: str
    id: int
    area_type: AreaType
    map_changes: list[MapChange]
    entry_points: list[EntryPoint]
    chests: list[Chest]

    def __init__(self, name: str, id: int, area_type: AreaType) -> None:
        self.name = name
        self.id = id
        self.area_type = area_type
        self.map_changes = []
        self.entry_points = []
        self.chests = []

location_map: dict[tuple[AreaType, int], Location] = {}

def generate() -> None:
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

            if id in area_names[area_type]:
                name = area_names[area_type][id]
            else:
                name = f"{area_type}{id}"
                print(f"No name for {name}")

            loc = Location(name, id, area_type)
            location_map[(area_type, id)] = loc

            with open(f"{root}/{"/".join(dirs)}/{file}") as scene:
                entry_point_id: int|None = None
                chest_id: int|None = None
                chest_position: tuple[float, float, float]|None = None
                for line in scene:
                    if chest_id == None:
                        # Chest ID
                        re_groups = regex.match("link.*id=(\\d+)", line)
                        if re_groups:
                            chest_id = int(re_groups.group(1))
                            continue
                    elif chest_position:
                        # Chest Item
                        re_groups = regex.match("\\s*give_item\\(item=(\\d+).*qty=(\\d+)", line)
                        if re_groups:
                            loc.chests.append(Chest(
                                chest_id,
                                int(re_groups.group(1)),
                                int(re_groups.group(2))
                            ))
                            chest_id = None
                            chest_position = None
                            continue


                    if entry_point_id == None:
                        # Entry Point ID
                        re_groups = regex.match("warp\\s.*id=(\\d+)", line)
                        if re_groups:
                            entry_point_id = int(re_groups.group(1))
                            continue

                    if entry_point_id or (chest_id and not chest_position):
                        # Entry Point/Chest Position
                        re_groups = regex.match("\\s*position = \\((-?\\d+\\.\\d+), (-?\\d+\\.\\d+), (-?\\d+\\.\\d+)\\)", line)
                        if re_groups:
                            position = (float(re_groups.group(1)), float(re_groups.group(2)), float(re_groups.group(3)))
                            if entry_point_id:
                                loc.entry_points.append(EntryPoint(entry_point_id, position))
                                entry_point_id = None
                                continue
                            elif chest_id:
                                chest_position = position
                                continue


                    # Map Change
                    re_groups = regex.match("\\s*map_change\\(area_type=([1-5]), stage=(\\d+).*entry_point=(\\d+)", line)
                    if re_groups:
                        loc.map_changes.append(MapChange(AreaType(int(re_groups.group(1))), int(re_groups.group(2)), int(re_groups.group(3))))
                        continue

    with open("location_data.json", "w") as f:
        f.write("{")
        first = True
        for (area_type, id), location in location_map.items():
            if not first:
                f.write(",")
            f.write(f'\n    "{area_type}{id}" : {{\n')
            f.write(f'        "name" : "{location.name}",\n')
            f.write(f'        "id" : {location.id},\n')
            f.write(f'        "area_type" : "{location.area_type.value}",\n')
            f.write(f'        "map_changes" : [\n')
            first = True
            for map_change in location.map_changes:
                if not first:
                    f.write(",")
                first = False

                f.write(f'\n            {{\n')
                f.write(f'                "dest_area_type" : "{map_change.dest_area_type}",\n')
                f.write(f'                "dest_stage" : {map_change.dest_stage},\n')
                f.write(f'                "dest_entry_point" : {map_change.dest_entry_point}\n')
                f.write(f'            }}')
            f.write("\n        ],\n")
            f.write(f'        "entry_points" : [')
            first = True
            for entry_point in location.entry_points:
                if not first:
                    f.write(",")
                first = False

                f.write(f'\n            {{\n')
                f.write(f'                "id" : {entry_point.id},\n')
                f.write(f'                "position" : {entry_point.id}\n')
                f.write(f'            }}')
            f.write("\n        ],\n")
            f.write(f'        "chests" : [')
            first = True
            for chest in location.chests:
                if not first:
                    f.write(",")
                first = False

                f.write(f'\n            {{\n')
                f.write(f'                "id" : {chest.id},\n')
                f.write(f'                "item_id" : {chest.item_id},\n')
                f.write(f'                "item_qty" : {chest.item_qty}\n')
                if chest.barrier != BarrierType.NONE:
                    f.write(f',\n                "barrier_type" : {chest.barrier.value}\n')
                f.write(f'            }}')
            f.write("\n        ]")
            f.write("\n    }")
            first = False
        f.write("\n}")

def get_area_name_for_point(world_x: float, world_z: float) -> str:
    x = floor((world_x + WORLD_SIZE[0]/2) * area_world.width/WORLD_SIZE[0])
    y = floor((world_z + WORLD_SIZE[1]/2) * area_world.height/WORLD_SIZE[1])
    return area_names[AreaType.WORLD][area_world_bytes[y * area_world.width + x]]


if __name__ == "__main__":
    area_world: BMP = BMP("data/area_world.bmp")
    area_world_bytes: bytes = area_world.to_indices()

    area_names: dict[AreaType, dict[int, str]] = {}
    with open("data/namelist_map_us.u16", "r", encoding="utf-16") as namelist:
        namelist_reader = DictReader(namelist)
        map_id_field = namelist_reader.fieldnames[1] # type: ignore
        warp_id_field = namelist_reader.fieldnames[2] # type: ignore
        name_field = namelist_reader.fieldnames[3] # type: ignore
        indoor_letter = None
        indoor_index = 0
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
                    area_names[AreaType.TOWN][id] = row[name_field]

            # Dungeons
            if re_groups.group(1) == "dg":
                id = int(re_groups.group(2) + re_groups.group(3))
                if AreaType.DUNGEON not in area_names:
                    area_names[AreaType.DUNGEON] = {}
                if id not in area_names[AreaType.DUNGEON]:
                    area_names[AreaType.DUNGEON][id] = row[name_field]

            # Indoor
            if re_groups.group(1) == "bi":
                if indoor_letter == None:
                    indoor_letter = re_groups.group(3)
                elif re_groups.group(3) > indoor_letter:
                    indoor_index += 1
                else:
                    indoor_index = 0

                id = int(re_groups.group(2) + f"{indoor_index:02d}" + re_groups.group(4))
                if AreaType.INDOOR not in area_names:
                    area_names[AreaType.INDOOR] = {}
                if id not in area_names[AreaType.INDOOR]:
                    area_names[AreaType.INDOOR][id] = row[name_field]

            # World
            if re_groups.group(1) == "wd":
                id = int(row[warp_id_field]) if row[warp_id_field] else None
                if id and id < 0:
                    if AreaType.WORLD not in area_names:
                        area_names[AreaType.WORLD] = {}
                    area_names[AreaType.WORLD][abs(id)] = row[name_field]

            # Cube Worlds
            if re_groups.group(1) == "wc":
                id = int(re_groups.group(2) + re_groups.group(3))
                if AreaType.CUBE not in area_names:
                    area_names[AreaType.CUBE] = {}
                if id not in area_names[AreaType.CUBE]:
                    area_names[AreaType.CUBE][id] = row[name_field]

    generate()