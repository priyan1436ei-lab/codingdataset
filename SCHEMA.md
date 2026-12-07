# Schema v1.0

All JSONL files are UTF-8. Blank lines are not used. Each line is a single object.

## Notes

Required fields: `id`, `group_id`, `split`, `language`, `topic`, `prerequisites`, `difficulty`, `notes`, `code`, `expected_output`, `walkthrough`, `common_mistake`, `tamil_summary`, `thenglish_summary`, `verification`.

- `id`: stable note identifier within v1, such as `note-001`.
- `group_id`: family identifier shared by translations and explicitly linked examples.
- `split`: `train`, `validation`, or `test`.
- `language`: coding language/topic group. SQL means SQLite in this version.
- `prerequisites`: a list of informal prerequisite concepts; `none` means introductory.
- `difficulty`: `beginner` or `intermediate`; not a standardized assessment score.
- `notes`: English explanation, separate from source code.
- `code`: self-contained demonstration for console/SQL topics; documented document or fragment for HTML/CSS.
- `expected_output`: exact authored stdout text without trailing newline, or null for browser markup. SQLite rows use `|` as a display separator; SQL NULL would display as `NULL`.
- `walkthrough`, `common_mistake`: explanatory English text.
- `tamil_summary`, `thenglish_summary`: localized summaries, not independently sourced notes.
- `verification`: `status` is `passed` or `not_executed`. Passed includes `actual_output` and the check description. Not-executed includes a reason. Builder failures stop generation.
- `content_origin`, `human_reviewed`, `source_urls`, `license_note`: provenance; empty URLs mean no ingested external source.
- `syllabus_alignment`: null because no university/regulation mapping was supplied.
- `code_environment`: intended language/runtime context. Intended compatibility for unexecuted code is not an observed test result.

## Conversations

`id`, `group_id`, `split`, `task`, `programming_language`, `response_language`, `difficulty`, `source_note_ids`, `synthetic`, `human_reviewed`, `messages`.

- `response_language`: `en` (English), `ta` (Tamil script), `ta-Latn` (informal Romanized Tamil / Thenglish). Code keywords remain in their language.
- `task`: requested tutoring behavior, such as `debug`, `clarify`, `code_only`, `hint`, `trace`, or `explain_with_example`.
- `source_note_ids`: references within this dataset; empty for standalone dialogues. An overlap link does not imply that the dialogue was copied from the note.
- `messages`: ordered objects with `role` and `content`. First role is system; subsequent roles alternate user/assistant; last is assistant.
- `example_verification`: optional execution record for a standalone supplemental code example.

Only the `messages` array is normally supplied to a chat fine-tuning data collator. The additional fields are for filtering, traceability, quality control, and split management. Do not include expected test answers in training inputs.

## RAG rows

`id`, `source_note_id`, `group_id`, `split`, `language`, `title`, `text`, `synthetic`, `human_reviewed`.

Each row is one whole note with code and explanation. Further tokenizer-aware chunking may be needed for your embedding model. Keep code blocks and their assumptions together. There are no precomputed vectors, embeddings, token counts, or external source citations in this package.
