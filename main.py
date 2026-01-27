from SpaceNetwork.classes import Satellite, RelayPacket, Planet
from SpaceNetwork.functions import smart_send_packet
from SpaceNetwork.space_network_lib import Packet
from SpaceNetwork.errors import BrokenConnectionError

earth = Planet("Earth", 0)
sat1 = Satellite("Sat1", 100)
sat2 = Satellite("Sat2", 200)
sat3 = Satellite("Sat3", 300)
sat4 = Satellite("Sat4", 400)


lst = [sat1, sat2, sat4, sat3, earth]
msg = Packet("Hello", sat2, sat4)

try:
    smart_send_packet(lst, msg)
except BrokenConnectionError:
    print("transmission failed")
