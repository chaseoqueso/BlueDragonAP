from test.bases import WorldTestBase

from ..world import BlueDragonWorld

class BlueDragonTestBase(WorldTestBase):
    game = "Blue Dragon"
    world: BlueDragonWorld
