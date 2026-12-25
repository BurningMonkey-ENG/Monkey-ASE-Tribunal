# CLAUDE.md

Context for AI coding assistants working in this repository.

## What this project is

A course project (ASE, "Tribunal"). Several LLMs play personas from the Jon Snow Case Asset Pack: four advocates argue, three judges rule. Models are called through OpenRouter's OpenAI-compatible API.

## Rules from the asset pack that the code must keep

- Every advocate and every judge runs in its own, separate conversation.
- Every advocate gets the same charge sheet and nothing else as the user message.
- Each judge gets the charge sheet plus all four advocate arguments. A judge never sees another judge's ruling.
- Verdicts are never merged or averaged. Each judgment is reported on its own.
- A judge's verdict is exactly `JUSTIFIED` or `NOT JUSTIFIED`.

## How prompts are assembled

- Persona files in `prompts/personas/` start with metadata between `---` lines (id, name, role, source, and side for advocates). Strip it before sending.
- System prompt = persona body + the matching file in `prompts/formats/`.
- Outputs use fixed `##` headings in order. Advocates: Position, Argument, Strongest point against you, Doubt, Closing. Judges: Verdict, Main principle, Reasons, Strongest objection, Doubt.
- Facts in the charge sheet are numbered F1 to F8.

## Conventions

- Python 3.10+, code in `src/tribunal/`, tests in `tests/` with pytest.
- The model for each role is set in `config.yaml`, never hard-coded.
- The OpenRouter key comes from the `OPENROUTER_API_KEY` environment variable (`.env`). Never commit it.
- Tests must not call the real API: mock the client.
- Commit messages say what changed, in a full phrase.
