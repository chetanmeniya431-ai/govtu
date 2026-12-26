---
title_gu: ડાયનેમિક પ્રોગ્રામિંગ (Dynamic Programming)
title_en: Basic Dynamic Programming (Concept)
section: ta-programming
order: 15
marks_weight: 2
---

## આ શું છે?
- **Dynamic Programming (DP)** = મોટો પ્રશ્ન **નાના પ્રશ્નોમાં** તોડો, દરેક નાના પ્રશ્નનો જવાબ **એક વાર** ગણો અને **યાદ રાખો** — ફરી ગણવો ન પડે.
- 1 + 1 + 1 + 1 = 4. હવે "+1"? → 5. ફરી શરૂથી ન ગણ્યું — **જૂનો જવાબ યાદ હતો**. આ જ DP.
- નામ આપનાર: **રિચર્ડ બેલમેન (Richard Bellman), 1950 ના દાયકામાં**.

## નિયમ
### 1. DP ક્યારે લાગે? — બે શરત
1. **Overlapping subproblems:** એક જ નાનો પ્રશ્ન **વારંવાર** આવે (Fibonacci માં f(3) અનેક વાર).
2. **Optimal substructure:** મોટાનો શ્રેષ્ઠ જવાબ નાનાના શ્રેષ્ઠ જવાબોથી બને.

### 2. બે રીત

| | **Memoization (Top-down)** | **Tabulation (Bottom-up)** |
|---|---|---|
| શરૂઆત | મોટા પ્રશ્નથી, recursion | નાનાથી, loop |
| ક્યાં સાચવે | જરૂર પડે ત્યારે (map / array) | આખું **ટેબલ** ભરે |
| Stack | વપરાય (overflow શક્ય) | નહીં |
| ક્યારે સારું | બધા નાના પ્રશ્ન જરૂરી ન હોય | બધા જોઈએ |

```python
# Memoization
from functools import lru_cache
@lru_cache(None)
def fib(n): return n if n < 2 else fib(n-1) + fib(n-2)

# Tabulation
def fib2(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
```
- સાદું recursion: **O(2ⁿ)** → DP: **O(n)**. ઉપરનું fib2: જગ્યા O(1).

### 3. પ્રખ્યાત DP પ્રશ્નો (નામ ઓળખો)

| પ્રશ્ન | શું | સમય |
|---|---|---|
| **0/1 Knapsack** | થેલીમાં વધુમાં વધુ કિંમત, વસ્તુ આખી | O(nW) |
| **LCS** (Longest Common Subsequence) | બે શબ્દમાં સામાન્ય લાંબો ક્રમ (`diff`, DNA) | O(mn) |
| **LIS** | લાંબામાં લાંબો ચડતો ક્રમ | O(n log n) / O(n²) |
| **Coin change** | ઓછામાં ઓછા સિક્કા | O(n × amount) |
| **Edit distance** | શબ્દ બદલવા ઓછામાં ઓછા ફેરફાર (spell check) | O(mn) |
| Matrix chain | ગુણાકારનો શ્રેષ્ઠ ક્રમ | O(n³) |
| Floyd-Warshall | બધા ટૂંકા રસ્તા | O(V³) |

### 4. ત્રણ પદ્ધતિ વચ્ચેનો ફરક

| | **Divide & Conquer** | **Greedy** | **DP** |
|---|---|---|---|
| નાના પ્રશ્ન | **સ્વતંત્ર** | એક જ રસ્તો | **ફરી ફરી આવે (Overlapping)** |
| નિર્ણય | — | **હાલ શ્રેષ્ઠ** લાગે તે | બધા વિકલ્પ તપાસી શ્રેષ્ઠ |
| જવાબ | સાચો | હંમેશા શ્રેષ્ઠ **નહીં** | **શ્રેષ્ઠ (Optimal)** |
| ઉદાહરણ | Merge / Quick sort, Binary Search | Kruskal, Prim, Dijkstra, **Fractional** knapsack, Huffman | **0/1** knapsack, LCS |

- **Backtracking** = એક રસ્તો અજમાવો, ન ચાલે તો **પાછા ફરી** બીજો: **N-Queens**, Sudoku, ભુલભુલામણી (Maze).
- **Branch and Bound** = backtracking + મર્યાદા મૂકી નકામી ડાળી કાપવી · **Brute force** = બધું જ તપાસવું.

## ટ્રિક
- પ્રશ્નમાં "**minimum / maximum / કેટલી રીતે**" + ફરી આવતા નાના પ્રશ્ન → **DP**.
- **Fractional knapsack → Greedy; 0/1 knapsack → DP.** (અપૂર્ણાંક લઈ શકાય તો લોભી ચાલે.)
- **"Memo = યાદદાસ્ત નોંધ (ઉપરથી), Table = કોષ્ટક (નીચેથી)".**

## ઉદાહરણ
**ઉદાહરણ 1 (સીડી):** 1 કે 2 પગલાં ચડી શકાય. 5 પગથિયાં કેટલી રીતે?
- f(1) = 1, f(2) = 2, f(3) = 3, f(4) = 5, f(5) = **8** (Fibonacci જેવું)

**ઉદાહરણ 2 (Coin):** સિક્કા 1, 3, 4 રૂ. ₹6 માટે ઓછામાં ઓછા સિક્કા?
- Greedy: 4 + 1 + 1 = 3 ✗ · DP: 3 + 3 = **2** ✔ (Greedy હંમેશા શ્રેષ્ઠ નહીં)

**ઉદાહરણ 3 (LCS):** "ABCBDAB" અને "BDCABA" ની LCS ની લંબાઈ? → **4** (દા.ત. BCBA)

**ઉદાહરણ 4:** Merge sort DP છે? → **ના** — નાના પ્રશ્ન સ્વતંત્ર → Divide & Conquer.
