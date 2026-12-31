# Parts of a visual

What each part is for, and the mistake that usually comes with it. A visual rarely needs more than three.

## The number

- The largest element. Its name above it, small. The unit once.
- Round it to what changes a decision: `12.4M`. The exact value goes in the tooltip.
- **Mistake:** the number of the last row in place of the total. In a visual with one row for each month, aggregate first.

## The comparison

- A number alone is neither good nor bad. Put one next to it: the target, or the same period of last year. Not both with the same size.
- Say what it is compared with: "+7% vs December 2025", not "+7%".
- **Mistake:** an arrow up in green for a cost. The arrow says the direction, and the color says if it is good.

## The progress bar

- From zero to the target, with the percentage in words.
- **Mistake:** hiding what passes 100%. The bar can stop there, and the text cannot.

## The months

- Columns when each month matters, a line when the direction matters.
- Few labels: the last one, and perhaps the best and the worst.
- Sort by the number of the month. By name, April comes first.
- **Mistake:** an open month next to complete ones, with nothing to say so.

## The status

- A word, a color, and always in the same place.
- With several items, only the ones that need attention have color.
- **Mistake:** three lights, with two of them off. A word takes less space and says more.

## The ranking

- Horizontal bars, the name on the left and the value at the end.
- Say what the group is: "7 stores", "stores in the North".
- The position comes from a measure (`dax-patterns.md` in `dax-measures`).
- **Mistake:** calculating the position in Vega. Vega only knows the rows that arrived: click one store, and it becomes the first.

## The card of a store or person

- Who it is, how they are doing, and since when. In this order.
- It needs exactly one selected. With several, ask for one, and do not show the first that arrives.
- A person's results are personal data. Check the privacy rule in `AGENTS.md`.
- **Mistake:** a photo from an address. Deneb may block it in the Service. Put a native image visual over an empty space.

## The gauge

- Only for one value, between limits that everyone knows: the occupancy of a room, from 0% to 100%.
- **Mistake:** choosing the maximum so that the needle looks good.

## The line that separates

- Try more space first. Then a very light background. A line is the last option.
