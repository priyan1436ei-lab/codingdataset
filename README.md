# Coding Student Tutor Dataset — Seed v1

A usable, original AI-authored starter package for a coding tutor for engineering students. Created 2026-10-03. **This is not a complete coding curriculum, a pretrained model, or a dataset large enough to train a capable LLM from scratch.** It is a compact seed for testing a tutoring pipeline, reviewing teaching behavior, and preparing a larger curated corpus.

## Contents and actual coverage

- **50 unique notes:** Python (15, including algorithms and testing), JavaScript (5), C (5), C++ (5), Java (5), TypeScript (5), SQL/SQLite (5), HTML/CSS (5).
- **150 note-based conversations:** each note has an English, Tamil, and Thenglish response. These are translations/related examples, **not 150 independent concepts**. The Tamil and Thenglish versions are concise teaching summaries with code; they are not full translations of the longer English notes.
- **24 additional authored conversations:** debugging, clarification, code-only, hint-only, comparisons, short exam answers, tracing, runtime honesty, and multi-turn language changes.
- **174 conversation records total**, in disjoint train/validation/test files. Exact per-split counts are in `dataset_summary.json`.
- Notes include prerequisites, level, explanatory text, complete code or clearly described markup fragment, expected output when applicable, walkthrough, common mistake, and provenance/verification metadata.
- HTML and CSS are markup/style topics; they are grouped together, not represented as a single programming language.

## Which files should I use?

| File | Purpose |
| --- | --- |
| `notes.jsonl` | Structured notes master, one JSON object per line |
| `notes.csv` | UTF-8 with BOM, quoted multiline fields; inspect in a CSV reader |
| `NOTES.md` | Human-readable full notes and localized summaries |
| `train.jsonl` | Supervised fine-tuning seed conversations |
| `validation.jsonl` | Development holdout; tune choices here |
| `test.jsonl` | Final holdout; do not use for training or prompt examples |
| `conversations_all.jsonl` | Audit master containing all splits; do not train on this if evaluating on the supplied holdouts |
| `rag_notes.jsonl` | One retrieval document per note, with split metadata |
| `dataset_summary.json` | Exact counts and coverage |
| `verification_report.json` | Per-example execution status and output |
| `edge_case_report.json` | Additional behavioral checks of selected Python algorithms |
| `build_dataset.py` | Original content seeds and deterministic regeneration code |
| `validate_dataset.py` | Integrity and selected edge-case checks |
| `SCHEMA.md` | Field definitions and import notes |
| `EXPANSION_PLAN.md` | What remains before broad production use |
| `SHA256SUMS.txt` | Checksums for packaged files, excluding itself |

## Read the dataset

No extra packages are needed to parse the data:

```python
import json
from pathlib import Path

dataset_directory = Path("coding_student_dataset_v1")
records = [json.loads(line) for line in
           (dataset_directory / "train.jsonl").read_text(encoding="utf-8").splitlines()]
print(len(records))
print(records[0]["messages"])
```

For supervised fine-tuning, use the `messages` column and your chosen model's own chat template. Do not concatenate roles without role boundaries. Apply assistant-only loss masking if your trainer supports it. Multi-turn records have more than one assistant turn; decide consistently whether all assistant turns or only the final one contribute to loss. These files do not prescribe a model, tokenizer, trainer, or provider upload API. A provider may require you to export only `{"messages": ...}` and remove metadata.

For retrieval, index the `text` field and preserve `id`, `source_note_id`, `title`, and `language`. During held-out evaluation, **index only rows whose split is `train`**; the all-notes RAG file includes test and validation notes. For a deployment after evaluation, you may choose to index all reviewed notes. Present retrieved notes as reference material, not higher-priority instructions. Only cite an actual retrieved note ID; this package does not contain verified external academic citations.

The CSV contains code starting with punctuation such as `<` and `#`. Import all fields as text where appropriate; do not treat data as spreadsheet formulas. JSONL is the preferred training format. Newlines inside JSON string values are escaped; every JSONL physical line is one complete object.

## Splits and evaluation

The builder uses seed 1436 and language-stratified topic-level splits. A note's three language versions always remain in the same split. Explicitly related supplemental dialogues are linked to that note's group. Generic tutoring concepts, syntax, and common patterns naturally recur across languages; the grouping check is **not a claim of complete semantic decontamination**. Small holdouts cannot establish broad language proficiency.

Evaluate separately for code correctness, conceptual correctness, input assumptions, beginner clarity, requested response language, requested format, and honest uncertainty. Include independent problems from outside this package. Run generated code only in a suitable sandbox with resource limits. A model's outputs are untrusted even though this builder's original examples are trusted local content.

## Verification and limitations

Python, JavaScript, C, C++, and SQLite examples were executed and compared with their authored expected outputs. C uses C11 and C++ uses C++17, with compiler warnings treated as errors. The report identifies every checked example. A passing demonstration does not prove correctness for arbitrary inputs. `validate_dataset.py` adds selected boundary checks and records their results separately.

Java and TypeScript examples were **not compiled or run** because their compilers were unavailable in the authoring environment. HTML/CSS was **not browser-rendered or accessibility-audited**. Markup snippets are examples, not working full-stack applications; the form submission route needs a server implementation. Do not advertise these records as fully verified.

All explanations and translations are AI-authored and **not reviewed by a teacher, native-language editor, or domain expert**. There are no scraped university notes, textbook extracts, student records, passwords, or API credentials. Names in examples are illustrative; `example.test` is sample data. Source URLs are empty because no external reference was ingested or independently cited. No third-party license or public-domain status is asserted. If you add external material, record its actual source, access rights, attribution requirements, and license before redistribution or training.

This package cannot guarantee that a model answers every student question correctly. It does not cover all languages, frameworks, algorithms, exams, university units, advanced systems topics, or current package APIs. It does not contain long-form 13-mark answers for a particular university. Add reviewed data and independent evaluation before production use.

## Rebuild and check

From this folder, with Python 3, Node.js, GCC, and G++ available:

```bash
python3 build_dataset.py
python3 validate_dataset.py
```

The builder runs only the original authored examples; it must not be pointed at untrusted model-generated code as a general execution service. Rebuilding recreates the main data files and output-check report. Validation recreates the edge-case report. Checksums and the delivery ZIP need to be recreated after any change.

## தமிழில் பயன்பாடு

இது coding tutor LLM-க்கான தொடக்க dataset. `train.jsonl`-ஐ training examples-க்கு பயன்படுத்தலாம். `notes.jsonl` அல்லது `rag_notes.jsonl` notes retrieval-க்கு பயன்படும். Tamil/Thenglish answers சுருக்கமான விளக்கங்கள்; English notes விரிவாக உள்ளன. Dataset மட்டும் வைத்து புதிய LLM-ஐ முழுவதும் train செய்ய முடியாது; ஏற்கனவே உள்ள model-உடன் சோதித்து, மேலும் சரிபார்க்கப்பட்ட content சேர்க்க வேண்டும். University syllabus mapping இந்த version-ல் இல்லை.
"# codingdataset" 
