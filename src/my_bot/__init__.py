"""MyBot, a StarCraft II bot built on NachOS.

`api` is the bot. It does nothing yet: give it handlers, such as one that runs every turn,

    from sc2nachos.events import TurnEvent

    @api.on(TurnEvent)
    def play_a_turn(_: TurnEvent) -> None:
        ...

and NachOS's `examples/` for whole bots, and its docs at https://maxnus.github.io/NachOS/, show what goes in them.
"""

from sc2nachos import Api

api = Api()
