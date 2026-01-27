import time

from SpaceNetwork.errors import BrokenConnectionError
from SpaceNetwork.space_network_lib import TemporalInterferenceError, DataCorruptedError, LinkTerminatedError, \
    OutOfRangeError, SpaceNetwork, Packet

network = SpaceNetwork(level=6)


def attempt_transmission(packet):
    while True:
        try:
            network.send(packet)
            return

        except TemporalInterferenceError:
            print("Interference, waiting...")
            time.sleep(2)

        except DataCorruptedError:
            print("Data corrupted, retrying...")

        except LinkTerminatedError:
            print("Link lost")
            raise BrokenConnectionError

        except OutOfRangeError:
            print("Target out of range")
            raise BrokenConnectionError


def smart_send_packet(lst_space_entity, packet):
    sender = packet.sender
    receiver = packet.receiver

    if sender.distance_from_earth < receiver.distance_from_earth:
        srt_lst_se = sorted(lst_space_entity, key=lambda sat: sat.distance_from_earth)
    else:
        srt_lst_se = sorted(lst_space_entity, key=lambda sat: sat.distance_from_earth, reverse=True)

    sender_i = srt_lst_se.index(sender)
    receiver_i = srt_lst_se.index(receiver)

    srt_lst_se = srt_lst_se[sender_i:receiver_i + 1]
    srt_lst_se.reverse()

    f_pac = Packet(packet.data, srt_lst_se[1], srt_lst_se[0])
    del srt_lst_se[0]
    return relay_wrapper(f_pac, srt_lst_se)


def relay_wrapper(packet, lst_sat):
    from SpaceNetwork.classes import RelayPacket

    if len(lst_sat) == 1:
        return attempt_transmission(packet)
    else:
        packet = RelayPacket(packet, lst_sat[1], lst_sat[0])
        del lst_sat[0]
        relay_wrapper(packet, lst_sat)
