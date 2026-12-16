# Edge-IIoTset Knowledge Base Paraphrases

## Overview
This file documents the generation of paraphrased knowledge-base descriptions for the Edge-IIoTset dataset.

## Generation Details
- Dataset: Edge-IIoTset
- Original classes: 15
- Paraphrases per class: 5
- Total paraphrases: 75
- Source: Original descriptions in `kb_edgeiiotset.jsonl`
- Generation model: ChatGPT (GPT-6)
- Generation method: Manual paraphrase generation

## Paraphrase Rules
1. Preserve the original technical meaning.
2. Do not introduce unsupported facts.
3. Do not mention other attack types.
4. Keep each description between 50 and 90 words.
5. Use different wording and sentence structures.

## Output
File: `paraphrases_edgeiiotset_vrinda.jsonl`

Each entry contains:
- `id`
- `dataset`
- `label`
- `variant`
- `source_type`
- `description`

## Validation
- 75 valid JSONL entries.
- 75 unique IDs.
- Five paraphrases for each of the 15 classes.
- All entries use the `edgeiiotset` dataset identifier.
- All descriptions passed the 50–90 word-count check.