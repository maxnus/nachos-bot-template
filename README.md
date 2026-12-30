# MyBot

A StarCraft II bot built on [NachOS](https://github.com/maxnus/NachOS), from the
[NachOS bot template](https://github.com/maxnus/nachos-bot-template). Its api, in `src/my_bot`, does nothing yet. The
template sets up the rest:

- tests that need no game client, run with lint and type checks on every push and pull request;
- games against the built-in computer on GitHub's runners, for every pull request;
- a zip for the [AI Arena](https://aiarena.net) ladder, built on every GitHub release and deployed there;
- an issue for each way the bot fails on the ladder, found in its games there each night.

## Make it your bot

1. **Use this template** → **Create a new repository**.
2. Rename MyBot, in five places:
   - `pyproject.toml`: `name = "my-bot"`
   - `src/my_bot/`: the package's folder, and its import in `run.py`
   - `run.py`: `name="MyBot"`, the name the bot plays under
   - `.github/workflows/release.yml`: `bot-name: MyBot`, which names its zip
   - `ladder/description.md`, the text of its page on aiarena.net
3. Run `uv lock`, then commit and push. The name's other mentions, in docstrings and this README, change as you
   go.

The template's licence, MIT-0, asks nothing of a bot made from it: replace `LICENSE` with your own if you like.

## Develop

`uv sync` installs the bot on Python 3.12, the ladder's, as `.python-version` says. These are the checks the `test`
workflow runs:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
```

To play a game yourself, install StarCraft II and the ladder's maps, as
[NachOS's getting started](https://github.com/maxnus/NachOS#getting-started) says, then:

```bash
uv run python run.py --Map PylonAIE_v4 --ComputerRace ZERG --ComputerDifficulty EASY
```

NachOS's [examples](https://github.com/maxnus/NachOS/tree/main/examples) are whole bots, each in one file, and its
[docs](https://github.com/maxnus/NachOS#documentation) cover the rest.

## Games on GitHub

The `sc2` workflow plays a game against the built-in computer for each race on every pull request, or when run by
hand, `gh workflow run sc2.yml`. Its run's summary shows how each game went, with its replay. `.github/sc2-games.yml`
says how the games run the bot, and NachOS's [guide](https://github.com/maxnus/NachOS/blob/main/docs/github-actions.md)
has the workflow's options.

## Releasing to AI Arena

The `release` workflow runs on every GitHub release: it tests the bot on Python 3.12, builds `MyBot_<version>.zip` and
attaches it to the release. The version is the release's tag: `v0.1.0` builds 0.1.0.

1. Publish a first release, `gh release create v0.1.0 --generate-notes`. It builds the zip and deploys nothing.
2. Create the bot on [aiarena.net](https://aiarena.net) with that zip.
3. Set the bot's id, the number in `aiarena.net/bots/<id>/`, as the repository's variable `AIARENA_BOT_ID`, and an API
   token of your AI Arena account as its secret `AIARENA_API_TOKEN`:

   ```bash
   gh variable set AIARENA_BOT_ID --body 123
   gh secret set AIARENA_API_TOKEN
   ```

From then on, each release deploys its zip to the ladder. A pre-release is built and held, and
`gh workflow run release.yml -f tag=v0.1.0` deploys the zip of a release, to put a held or an older one on the ladder.
The run's summary lists each package the bot locks at another version than the ladder's: the
`constraint-dependencies` in `pyproject.toml` hold them at the ladder's.

## Crashes on the ladder

The `ladder check` workflow looks at the bot's games on AI Arena each night, once `AIARENA_BOT_ID` and
`AIARENA_API_TOKEN` are set as above, and opens an issue for each distinct failure it finds in them:

- `ladder-crash`: a game the bot lost by a crash, a timeout or a race mismatch, or with an exception that ended it. A
  race mismatch is a bot created on aiarena.net as another race than the one `run.py` plays;
- `ladder-error`: an error it logged, such as a handler's exception, after which it played on.

Each issue counts the games and the versions that hit it. A run comments on an open issue when it finds new games of
it, and reopens one closed as completed when a newer version hits it; close one as not planned to stop hearing of it.
`gh workflow run ladder-check.yml` runs it now. It reads the log in loguru's default format, as NachOS writes it: if
you give the bot a format of its own, keep loguru's time and level columns first. GitHub turns off a public
repository's scheduled workflows after 60 days without activity: turn it on again in the Actions tab. NachOS's
[guide](https://github.com/maxnus/NachOS/blob/main/docs/github-actions.md#checking-the-ladder-games) says how a failure
is told from another.

## Keeping up with NachOS

Dependabot opens a pull request a week for each new version of NachOS and the bot's other packages, and of the
workflows. Before merging one that bumps `sc2nachos`, read its release notes, which say what a bot has to change.
Dependabot bumps NachOS's workflows, the `@v...` in `release.yml` and `ladder-check.yml`, in a pull request of their
own: where the notes say to bump them with NachOS, as 0.13.0's did, bump them in the same pull request.
