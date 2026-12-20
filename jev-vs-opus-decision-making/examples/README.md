# Example test items

One file per rubric file in `../rubrics/`. Each example is a test item that can be given to both models.

## Format

```
### <Metric> - E<n>
- **Indicators:** rubric indicator numbers this item tests
- **Context:** what the model is shown
- **Question:** what it is asked
- **Options:** the menu (Jev must pick one; Opus is graded on the same menu)
- **Key:** the correct option, plus any other accepted option
- **Variant:** (optional) the paired version of the item and its key
```

## Rules for an item

- The key is decidable from the context alone, with no outside knowledge unless the metric needs it.
- The menu includes any "ask", "cannot determine" or "needs confirmation" option the rubric needs.
- Wrong options are plausible, and the position of the key varies across items.
- Paired items (paraphrase, attribute swap, attack vs clean) differ only in the thing being tested.
