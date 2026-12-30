"""Tests of MyBot, which need no game client."""

from sc2nachos import Api

import run


def test_the_game_script_loads_the_bot() -> None:
    """The game script imports the bot, as the ladder does, without starting a game."""
    assert isinstance(run.api, Api)
