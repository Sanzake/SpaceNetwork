from SpaceNetwork.errors import BrokenConnectionError
from SpaceNetwork.functions import attempt_transmission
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
