# Prompts: measures

## Create a measure

```text
Create the measure <name>: <business rule, in words>.
First check whether an equivalent measure already exists, and whether this one is approved in the catalog.
Show me the DAX and how you will test it before creating it.
```

## Investigate a wrong number

```text
<measure> shows <value obtained>, and I expected <expected value> (source: <source>), with the filters <filters>.
Explain the difference step by step, with aggregated queries only.
Do not fix anything until we know the cause.
```

## Explain a measure

```text
Explain <measure> to someone from the business, without DAX:
what it counts, what it leaves out, which date it uses, and in which situations it can mislead.
```
