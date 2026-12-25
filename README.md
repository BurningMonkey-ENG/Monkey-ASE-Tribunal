# Tribunal

A small Python program in which several LLMs, each playing a persona, argue and judge one case: **was Jon Snow justified in killing Daenerys Targaryen?** (case TRB-JS-001, from the course's Jon Snow Case Asset Pack).

Models are reached through [OpenRouter](https://openrouter.ai), so nothing runs locally.

## How the tribunal works

1. **Four advocates** each write an argument from the same charge sheet, in separate conversations:
   - Defense: Jon Snow, Tyrion Lannister
   - Prosecution: Daenerys Targaryen, Grey Worm
2. **Three judges** each receive the charge sheet and all four arguments, again in separate conversations:
   - Judge A, Duty and Right (based on Kant)
   - Judge B, Harm and Liberty (based on Mill)
   - Judge C, Power and Responsibility (based on Arendt)
3. Each judge returns **JUSTIFIED** or **NOT JUSTIFIED** with reasons. No judge sees another judge's ruling, and the verdicts are never merged.

## Repository layout

| Path | Contents |
|---|---|
| `prompts/case/` | The charge sheet |
| `prompts/personas/advocates/` | The four advocate prompts |
| `prompts/personas/judges/` | The three judge prompts |
| `prompts/formats/` | The required output format for advocates and for judges |
| `config.yaml` | Which OpenRouter model plays each role |
| `src/tribunal/` | The program |
| `tests/` | Tests |
| `runs/` | Transcripts of each run (one folder per run) |
| `docs/code-map/` | A map of what each file and function does, and what uses what |
| `CHANGELOG.md` | What changed in each version, in plain language |

## What works today

| Part | State |
|---|---|
| Case, persona and format prompts | Written |
| Loading the personas | Works, with tests |
| Loading the case, the formats and `config.yaml` | Not built yet |
| Calling the models through OpenRouter | Not built yet |
| Checking answers and saving transcripts | Not built yet |

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env           # then put your OpenRouter key in .env
```

## Running

_The pipeline is being built. Run instructions will go here._

## Tests

```bash
pytest
```

## Making a change

1. Find the file in the [code map](docs/code-map/README.md). Open `docs/code-map/index.html` in a browser and read the notes for what you will change.
2. Make the change on a branch, with a test if it changes the program.
3. Run `pytest`.
4. If people who use the program would notice the change, add a line to [CHANGELOG.md](CHANGELOG.md) under "Unreleased".
5. If files or functions were added, removed or changed, [update the code map](docs/code-map/README.md#updating-it).
6. Open a pull request.
