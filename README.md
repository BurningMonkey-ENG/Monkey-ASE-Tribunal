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
