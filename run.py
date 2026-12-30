"""MyBot's game script, which plays one game: the ladder's, or a local one against the built-in computer.

    uv run python run.py --ComputerRace ZERG --ComputerDifficulty EASY --Map PylonAIE_v4

AI Arena runs it from the bot's zip, and NachOS's match workflow, `.github/workflows/sc2.yml`, runs it for each game.
`run_from_command_line` lists the options it reads.
"""

from sc2nachos import Race, run_from_command_line

from my_bot import api

if __name__ == "__main__":
    run_from_command_line(api, race=Race.TERRAN, name="MyBot")
