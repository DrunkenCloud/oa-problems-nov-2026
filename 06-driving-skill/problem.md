# Driving Skill

**Difficulty:** Hard · **Points:** 250 · **Topics:** union-find, graphs, sorting

A country has `n` cities numbered `1` to `n`, connected by `m` two-way roads. Road `i` connects cities `u_i` and `v_i` and has a **difficulty** `w_i`. A driver with skill level `w` can drive on a road only if its difficulty is at most their skill: `w_i ≤ w`.

You are given `q` questions. Each question gives a starting city `u` and a skill level `w`, and asks:

**How many cities (counting `u` itself) can a driver with skill `w` reach from city `u`?**

The driver may use any number of roads, in any order, as long as every road used has difficulty at most `w`.

There may be several roads between the same pair of cities. No road connects a city to itself.

## Input Format

The first line contains three integers `n`, `m` and `q`.  
Each of the next `m` lines contains three integers `u_i`, `v_i` and `w_i`, describing a road.  
Each of the next `q` lines contains two integers `u` and `w`, describing a question.

## Constraints

- `1 ≤ n ≤ 2 · 10^5`
- `0 ≤ m ≤ 2 · 10^5`
- `1 ≤ q ≤ 2 · 10^5`
- `1 ≤ u_i, v_i ≤ n` and `u_i ≠ v_i`
- `1 ≤ w_i ≤ 10^9`
- `1 ≤ u ≤ n` and `0 ≤ w ≤ 10^9` for every question

## Output Format

Print `q` lines. Line `i` contains the answer to the `i`-th question, in the order the questions are given.

## Sample Input 0

```
5 4 4
1 2 3
2 3 5
3 4 2
4 5 7
3 5
1 4
2 7
5 6
```

## Sample Output 0

```
4
2
5
1
```

## Explanation 0

- Skill `5` from city `3`: roads `1–2` (difficulty 3), `2–3` (5) and `3–4` (2) are usable, so cities `{1, 2, 3, 4}` are reachable: `4`.
- Skill `4` from city `1`: only `1–2` and `3–4` are usable. From city `1` the driver reaches `{1, 2}`, so the answer is `2`.
- Skill `7` from city `2`: every road is usable, so all `5` cities are reachable.
- Skill `6` from city `5`: city `5`'s only road has difficulty `7`, so the driver can't leave: `1`.

## Sample Input 1

```
4 3 4
1 2 10
1 2 1
3 4 4
2 1
3 3
1 0
4 4
```

## Sample Output 1

```
2
1
1
2
```

## Explanation 1

There are two roads between cities `1` and `2`. With skill `1` the easier one (difficulty 1) is usable, so from city `2` the driver reaches `{1, 2}`. Road `3–4` needs skill `4`, so skill `3` gives `1` and skill `4` gives `2`. With skill `0` no road is usable, so the answer is `1`.

## Tests

5 of the 18 contest tests are included here: every test under 20 KB. The rest are large performance tests (up to 10 MB each) that check the time limit.

<details>
<summary>Test 00 (sample)</summary>

**Input**

```
5 4 4
1 2 3
2 3 5
3 4 2
4 5 7
3 5
1 4
2 7
5 6
```

**Expected output**

```
4
2
5
1
```

</details>

<details>
<summary>Test 01 (sample)</summary>

**Input**

```
4 3 4
1 2 10
1 2 1
3 4 4
2 1
3 3
1 0
4 4
```

**Expected output**

```
2
1
1
2
```

</details>

<details>
<summary>Test 02</summary>

**Input**

```
7 4 8
4 1 10
7 5 2
1 4 4
5 4 9
4 2
2 2
5 10
5 10
5 2
7 11
7 10
3 10
```

**Expected output**

```
1
1
4
4
2
4
4
1
```

</details>

<details>
<summary>Test 03</summary>

**Input**

```
8 9 8
1 3 4
8 5 6
3 4 4
3 5 4
3 6 4
7 2 6
6 4 1
3 2 1
7 5 1
2 4
1 4
2 2
5 1
4 5
6 4
1 10
7 1
```

**Expected output**

```
7
7
2
2
7
7
8
2
```

</details>

<details>
<summary>Test 04</summary>

**Input**

```
4 4 4
4 2 2
3 1 7
1 2 6
4 1 4
1 11
4 9
3 2
3 2
```

**Expected output**

```
4
4
1
1
```

</details>
