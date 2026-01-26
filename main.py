from SpaceNetwork.classes import Satellite
from SpaceNetwork.space_network_lib import SpaceNetwork, Packet

my_base = SpaceNetwork(level=1)

sat1 = Satellite("Sat1", 100)
sat2 = Satellite("Sat2", 200)

msg = Packet("hello Sat2", sat1, sat2)

my_base.send(msg)
