from SpaceNetwork.classes import Satellite, RelayPacket, Planet
from SpaceNetwork.functions import attempt_transmission
from SpaceNetwork.space_network_lib import Packet
from errors import BrokenConnectionError

earth = Planet("Earth", 0)
sat1 = Satellite("Sat1", 100)
sat2 = Satellite("Sat2", 200)

p_final = Packet("Hello from Earth!!", sat1, sat2)
p_earth_to_sat1 = RelayPacket(p_final, earth, sat1)

try:
    attempt_transmission(p_earth_to_sat1)
except BrokenConnectionError:
    print("Transmission failed")
