import time

from SpaceNetwork.errors import BrokenConnectionError
from SpaceNetwork.space_network_lib import TemporalInterferenceError, DataCorruptedError, LinkTerminatedError, \
    OutOfRangeError, SpaceNetwork

network = SpaceNetwork(level=5)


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
