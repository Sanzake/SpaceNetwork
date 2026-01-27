import time

from SpaceNetwork.classes import Satellite
from SpaceNetwork.space_network_lib import SpaceNetwork, Packet, TemporalInterferenceError, DataCorruptedError, \
    LinkTerminatedError, OutOfRangeError
from errors import BrokenConnectionError

my_base = SpaceNetwork(level=4)

sat1 = Satellite("Sat1", 100)
sat2 = Satellite("Sat2", 200)

msg = Packet("hello Sat2", sat1, sat2)


def attempt_transmission(packet):
    while True:
        try:
            my_base.send(packet)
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


try:
    attempt_transmission(msg)
except BrokenConnectionError:
    print("Transmission failed")
