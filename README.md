# 17-Day Chunk Practice

This set trains the 200 chunks through four active recalls: D0, D1, D3, and D7.

Daily order:

1. Do `06-review.md` first if it exists.
2. Preview `00-new-list.md`.
3. Read aloud from `01-examples.md`.
4. Do `02-guided-cn-en.md` with the required chunk given.
5. Do `03-guided-qa.md` with required chunks.
6. Do `05-speaking-writing-output.md` for connected output.
7. Several hours later, do `04-end-of-day-recall.md` without looking.
8. Check `99-answer-key.md` and copy mistakes into `wrong-list.md`.

File roles:

- `01-examples.md`: core frame, natural example, register, collocations, and selected usage warnings.
- `02-guided-cn-en.md`: a fresh context with the required chunk given.
- `03-guided-qa.md`: scenario answers; 12 different chunks enter open production.
- `04-end-of-day-recall.md`: phrase recall, cloze, and a new D0 transfer sentence without hints.
- `05-speaking-writing-output.md`: separate speaking and writing contexts with different chunk sets.
- `06-review.md`: D1 transfer, D3 synthesis, and D7 writing/speaking transfer.
- `99-answer-key.md`: model answers with target chunks marked; open it only after attempting the work.

Ordering:

- `00-new-list.md` and `01-examples.md` keep the chapter learning order.
- Exercise and review files use stable shuffled order, so answer keys still match after regeneration.

Quality status:

- Natural examples, D0 prompts, D1 prompts, and D3 prompts use independent contexts.
- Every one of the 200 chunks is explicitly assigned to guided QA, speaking, or writing.
- Speaking and writing use different required chunks and register-appropriate situations.
- QA, connected output, D3, D7, and final tasks include model answers and self-check criteria.
- The generator rejects duplicate prompts, near-duplicate contexts, missing target chunks, incomplete productive coverage, and model answers outside the required writing length.

Source files:

- `curated_extras.py`: original collocations and core examples.
- `v2_content.py`: V2 natural/guided contexts, usage notes, register notes, and targeted core fixes.
- `v2_tasks.py`: D0 guided QA plus separate speaking and writing tasks and models.
- `v2_reviews.py`: independent review translations, D3/D7 tasks, and final transfer test.
- `build_materials.py`: schedule, shuffling, rendering, answer synchronization, and quality gates.

Regenerate and validate with `python3 build_materials.py`.

Note: `take advantage` is trained as `take advantage of`, because that is the usable pattern.
