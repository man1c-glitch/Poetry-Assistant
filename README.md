# Poetry-Assistant

An approachable AI-powered poetry analysis helper. The assistant examines a poem's patterns, tone, originality, structure, imagery, and thematic significance while remaining self-aware that it is a bot. Reports balance encouragement with constructive suggestions.

## Features
- Lightweight heuristics to spot repetition, rhyme hints, and structural rhythms.
- Tone estimation using curated positive and negative lexical sets.
- Originality checks that highlight rare diction and potential clichés.
- Sensory imagery detection across visual, auditory, tactile, gustatory, and olfactory cues.
- Thematic keyword extraction to comment on the poem's significance.
- Friendly praise plus targeted revision suggestions tailored to the analysis.

## Usage
Install the project locally (Python 3.10+ recommended) and run the CLI:

```bash
python -m poetry_assistant.cli path/to/poem.txt
```

Omit the file path to provide a poem via standard input. The assistant prints a detailed report summarizing key findings, praise, and suggestions for strengthening the work.
