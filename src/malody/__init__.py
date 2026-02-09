"""
malody - An unofficial python package used to communicate with the mobile game, Malody's api.
"""

from .player import Player

__version__ = "0.1.1"
__all__ = ["Player"]

player = Player()