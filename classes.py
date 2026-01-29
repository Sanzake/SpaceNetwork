from SpaceNetwork.errors import BrokenConnectionError, SecurityBreachError
from SpaceNetwork.functions import attempt_transmission, decrypt_data, crypt
from SpaceNetwork.space_network_lib import SpaceEntity, Packet


class Satellite(SpaceEntity):
    def __init__(self, name, distance_from_earth):
        super().__init__(name, distance_from_earth)

    def receive_signal(self, packet):
        if isinstance(packet, RelayPacket):
            print(f"Unwrapping and forwarding to {packet.data.receiver}")
            try:
                attempt_transmission(packet.data)
            except BrokenConnectionError:
                print("Transmission failed")
        else:
            print(f"Final destination reached: {packet.data}")


class Planet(SpaceEntity):
    def __init__(self, name, distance_from_earth):
        super().__init__(name, distance_from_earth)

    def receive_signal(self, packet: Packet):
        pass


class RelayPacket(Packet):
    def __init__(self, packet_to_relay, sender, proxy):
        super().__init__(packet_to_relay, sender, proxy)

    def __repr__(self):
        return f"RelayPacket(Relaying [{self.data}] to {self.receiver} from {self.sender})"

class EncryptedPacket(Packet):
    def __init__(self, packet, key):
        super().__init__(packet.data, packet.sender, packet.receiver)
        self.data = crypt(packet.data, key)
        self.key = key

    def decrypt(self, key):
        if key != self.key:
            raise SecurityBreachError
        else:
            return decrypt_data(self.data, key)

