from SpaceNetwork.classes import Satellite, Planet, EncryptedPacket
from SpaceNetwork.functions import smart_send_packet
from SpaceNetwork.errors import BrokenConnectionError, SecurityBreachError

earth = Planet("Earth", 0)
sat1 = Satellite("Sat1", 100, 11)
sat2 = Satellite("Sat2", 200, 12)
sat3 = Satellite("Sat3", 300, 13)
sat4 = Satellite("Sat4", 400, 10)

lst_sat = [sat1, sat2, sat4, sat3, earth]
crypted_msg = EncryptedPacket("Hello", earth, sat4, 10)

try:
    smart_send_packet(lst_sat, crypted_msg)
except BrokenConnectionError:
    print("transmission failed")
except SecurityBreachError:
    print("invalid key")
