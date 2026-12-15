from pybmp import BMP
from csv import DictReader
from math import floor

WORLD_SIZE: tuple[int, int] = (12000, 12000)

def generate():
    pass

def get_area_name_for_point(world_x, world_z):
    x = floor((world_x + WORLD_SIZE[0]/2) * area_world.width/WORLD_SIZE[0])
    y = floor((world_z + WORLD_SIZE[1]/2) * area_world.height/WORLD_SIZE[1])
    return id_to_name[area_world_bytes[y * area_world.width + x]]


if __name__ == "__main__":
    area_world: BMP = BMP("data/area_world.bmp")
    area_world_bytes: bytes = area_world.to_indices()
    # color_to_id: 

    id_to_name: dict[int, str] = {}
    with open("data/namelist_map_us.u16", "r", encoding="utf-16") as namelist:
        namelist_reader = DictReader(namelist)
        id_field = namelist_reader.fieldnames[2] # type: ignore
        name_field = namelist_reader.fieldnames[3] # type: ignore
        for row in namelist_reader:
            id = int(row[id_field]) if row[id_field] else None
            if id and id < 0:
                id_to_name[abs(id)] = row[name_field]

    # generate()