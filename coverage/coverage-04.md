# Coverage 04 — mock-04 (harder edge cases: Maths 10 + Reasoning 10)

Solved using ONLY the site content after the coverage-03 fixes. This paper was written to probe edge cases.

| Q | Topic page | Status | Missing trick |
|---|---|---|---|
| 1 | speed/multiplication-tricks | covered | — |
| 2 | speed/squares-cubes | **partly** | Base method when a² has 3 digits (carry the extra digit left) |
| 3 | speed/fraction-percent | covered | — |
| 4 | speed/squares-cubes | **partly** | Base 1000: right part has 3 digits |
| 5 | speed/unit-digit | **partly** | Remainder ÷ 5 or ÷ 10 comes from the unit digit |
| 6 | speed/fraction-percent | covered | — |
| 7 | speed/multiplication-tricks | covered | — |
| 8 | speed/divisibility | covered | — |
| 9 | speed/multiplication-tricks | covered | — |
| 10 | speed/fraction-percent | covered | — |
| 11 | speed/number-series-primes | **not covered** | Pattern nⁿ (1, 4, 27, 256, 3125) |
| 12 | speed/number-series-primes | covered | — |
| 13 | speed/alphabet-positions | covered | — |
| 14 | speed/alphabet-positions | covered | — |
| 15 | speed/alphabet-positions | **partly** | Letters *between* = difference − 1 (common trap) |
| 16 | speed/clock-calendar | covered | — |
| 17 | speed/clock-calendar | **not covered** | Mirror time = 11:60 − time |
| 18 | speed/clock-calendar | covered | — |
| 19 | speed/clock-calendar | covered | — |
| 20 | speed/clock-calendar | **not covered** | Months that share a calendar (normal: Jan = Oct …) |

**Result: 13 / 20 fully covered (65%).** Lower because this paper targeted edge cases on purpose.

## Fixes made
- squares-cubes: carry rule + base 1000.
- unit-digit: remainder ÷ 5 / ÷ 10.
- number-series-primes: nⁿ pattern.
- alphabet-positions: "letters between" trap.
- clock-calendar: mirror time, same-calendar months.
