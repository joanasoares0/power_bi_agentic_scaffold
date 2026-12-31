# Prompts: modeling

## Design the model

```text
Analyze <tables or source>.
Propose the grain of each table, the facts, the dimensions and the relationships, with a diagram.
List what I need to confirm. Do not create anything yet.
```

## Check the impact of a change

```text
I want to <rename / delete / change the type of> <object>.
Show everything that depends on it, in the model and in the reports of this repository, and what would break.
Do not change anything.
```

## Add a source

```text
I want to add <source> to the model, to answer "<business question>".
Before proposing how to connect it, check the keys, duplicates, blanks, data types and date range,
and tell me which existing dimensions can be reused.
```
