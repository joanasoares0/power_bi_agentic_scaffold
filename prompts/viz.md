# Prompts: pages and visuals

## Review a page

```text
Does the page <page> answer the question "<business question>" for <audience>?
List at most 5 problems, by order of impact, each with a suggested fix.
Do not change anything.
```

## Fix a slow visual

```text
The visual <visual>, on the page <page>, is slow.
Find the cause: the DAX, the model or the visual itself. Propose the fix and wait for my approval.
Then show the time before and after, and prove that the numbers are identical with no filter and with <filters>.
```

## Choose a visual

```text
I want to show <measure> by <dimension> to <audience>, so that they can decide <decision>.
Propose 3 options, native visuals first, with one advantage and one drawback each.
Recommend one, and wait for my choice before building.
```
