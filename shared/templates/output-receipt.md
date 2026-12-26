# Output receipt

Every skill returns the same shape. The scores are the point; a
draft without them is a guess with good formatting.

## The format

```
DRAFT
  the message, plan or text, ready to use
  surface, audience and consent basis listed separately

SCORES
  overall score, and the seven dimensions
  the weakest component, named
  a concrete fix for it
  the revised version of that component
  any FAIL overrides, listed separately

NEXT
  the single next action
```

## The rules for filling it

- Weakest component first when something is weak. Do not lead
  with the total and let the problem hide inside it.
- A fix is concrete: the rewritten first line, not advice about it.
- Numbers in the draft are the team's own, or flagged
  `{{your number}}`.

## When a FAIL override fires

The draft does not ship. State the override, the line that
tripped it, and the rewrite that clears it. A FAIL is not a low
score to average away; it is a stop.

## When a score was REVIEWED, not COMPUTED

Some components are judged by reading, not by a tool: whether the
profile feels trustworthy, whether labels match behaviour. Mark
those REVIEWED and say what was checked. Never present a judgment
as a measurement.
