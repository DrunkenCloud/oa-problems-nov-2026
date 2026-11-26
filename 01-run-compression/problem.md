# Run Compression

**Difficulty:** Easy · **Points:** 50 · **Topics:** strings, implementation

A sensor writes its readings as a string of lowercase letters. These logs often contain long runs of the same letter, which waste space. To shrink a log, we compress **only the long runs**.

A *run* is a maximal block of consecutive equal letters. For example, `aaabcc` has three runs: `aaa`, `b` and `cc`.

You are given the log `s` and an integer `k`. Every run of length **L ≥ k** is replaced by its letter followed by `L` written in decimal. Runs shorter than `k` are left exactly as they are.

Print the compressed log.

## Input Format

The first line contains the string `s`.  
The second line contains the integer `k`.

## Constraints

- `1 ≤ |s| ≤ 2 · 10^5`
- `s` consists only of lowercase English letters (`a`–`z`).
- `1 ≤ k ≤ |s|`

## Output Format

Print a single line: the compressed string.

## Sample Input 0

```
aaabccddddde
3
```

## Sample Output 0

```
a3bccd5e
```

## Explanation 0

The runs are `aaa`, `b`, `cc`, `ddddd`, `e`. Only `aaa` (length 3) and `ddddd` (length 5) have length at least 3, so they become `a3` and `d5`. The rest stays the same, giving `a3bccd5e`.

## Sample Input 1

```
zzzzzzzzzzzz
1
```

## Sample Output 1

```
z12
```

## Explanation 1

The whole string is one run of 12 `z`s. Since `12 ≥ 1`, it becomes `z12`. Note that the count can have more than one digit.

## Tests

10 of the 18 contest tests are included here: every test under 20 KB. The rest are large performance tests (up to 10 MB each) that check the time limit.

<details>
<summary>Test 00 (sample)</summary>

**Input**

```
aaabccddddde
3
```

**Expected output**

```
a3bccd5e
```

</details>

<details>
<summary>Test 01 (sample)</summary>

**Input**

```
zzzzzzzzzzzz
1
```

**Expected output**

```
z12
```

</details>

<details>
<summary>Test 02</summary>

**Input**

```
bbaaababbba
4
```

**Expected output**

```
bbaaababbba
```

</details>

<details>
<summary>Test 03</summary>

**Input**

```
aaabbabaab
3
```

**Expected output**

```
a3bbabaab
```

</details>

<details>
<summary>Test 04</summary>

**Input**

```
bbbab
4
```

**Expected output**

```
bbbab
```

</details>

<details>
<summary>Test 05</summary>

**Input**

```
bbababbaba
2
```

**Expected output**

```
b2abab2aba
```

</details>

<details>
<summary>Test 06</summary>

**Input**

```
cccccccccccccccccccccbbbbbbbbbbbbbbbbbbbbbbbaaaaaaaaaaeeeeeeeeeeeddddddddddddddddcccccccccccccccccccccccceeeeeeeeeeeeeeeeeeeeeeaaaaaaeeeeeeedddddddddbbbbbbbbbbbeeeeeeeeeeeeeeeeeeeeaaaaaaaaaaaaaaaaddddddddddcccccccccccccccdddddddddddddddddddebbbbbbbbbbbbbbddddddeeeeeeeeeeeeeeeeeeeeeeeeeeaaaaaaabbbbbbbbbbbbbbbbbeeaaaaaaaaaeeeeaaaaaaaaaaaaaadddaaaaaaaaaaaccccdddddddddddddddddbbbbbbbbbbbbbbeeeeeeeeeeddddddddddddddddddddddaaaaaaaaaaaaaaaaaaaacccccccccccccccccccccccceeeeeeeeeeeeeeaaaabbbbbbbbbbbbbbbbbbbbbbbbbeeeeeeeeeeeeeeeeeeeeeeeeeeccccccceeeeeeeeecccccccccccccbbbbbbbbbbbdddeeaaaaaaaaaaaaaaaaaaaaaaaeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbeeeeeeeeeeeeeeeeecccccccccaaaaaaaaaaaaaaaaaaacccccccccccccccccccbbbbaaaaaaaabbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaeeeeeeeeeeeeeeeeeeedddddddddddaaaaadddddddcccccddddddddddddddddddddddddeeeeeeeeeeeeeecbbbbbbbbaaaaacbbbbbbbbbbbbbbbeeeeeeeeeebbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaabbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaccccccccccccceeeeeeeeeeeeecccccddddddddddddddddeeeeeeeeeeeeeeeeeeee
40
```

**Expected output**

```
cccccccccccccccccccccbbbbbbbbbbbbbbbbbbbbbbbaaaaaaaaaaeeeeeeeeeeeddddddddddddddddcccccccccccccccccccccccceeeeeeeeeeeeeeeeeeeeeeaaaaaaeeeeeeedddddddddbbbbbbbbbbbeeeeeeeeeeeeeeeeeeeeaaaaaaaaaaaaaaaaddddddddddcccccccccccccccdddddddddddddddddddebbbbbbbbbbbbbbddddddeeeeeeeeeeeeeeeeeeeeeeeeeeaaaaaaabbbbbbbbbbbbbbbbbeeaaaaaaaaaeeeeaaaaaaaaaaaaaadddaaaaaaaaaaaccccdddddddddddddddddbbbbbbbbbbbbbbeeeeeeeeeeddddddddddddddddddddddaaaaaaaaaaaaaaaaaaaacccccccccccccccccccccccceeeeeeeeeeeeeeaaaabbbbbbbbbbbbbbbbbbbbbbbbbeeeeeeeeeeeeeeeeeeeeeeeeeeccccccceeeeeeeeecccccccccccccbbbbbbbbbbbdddeeaaaaaaaaaaaaaaaaaaaaaaaeeeeeeeeeeeeebbbbbbbbbbbbbbbbbbbbbbbbeeeeeeeeeeeeeeeeecccccccccaaaaaaaaaaaaaaaaaaacccccccccccccccccccbbbbaaaaaaaabbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaaaaaaeeeeeeeeeeeeeeeeeeedddddddddddaaaaadddddddcccccddddddddddddddddddddddddeeeeeeeeeeeeeecbbbbbbbbaaaaacbbbbbbbbbbbbbbbeeeeeeeeeebbbbbbbbbbbbbbbbbbaaaaaaaaaaaaaabbbbbbbbbbbaaaaaaaaaaaaaaaaaaaaaaaaccccccccccccceeeeeeeeeeeeecccccddddddddddddddddeeeeeeeeeeeeeeeeeeee
```

</details>

<details>
<summary>Test 07</summary>

**Input**

```
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
9
```

**Expected output**

```
a1131
```

</details>

<details>
<summary>Test 08</summary>

**Input**

```
bbbaaaaaaabbbbaaaaaaaaabbbbbaaaabaaabbaaaabbbbbbbbbaaaaaabbbbbbbbaabbaaaabaaaaaaaaabbbbbaaaaaaaabbbbbbbbabbbbbaaaaaaaaabbbbbbaaaaabbbbbbabbbbbbbbbabbbbbbaaaaabbbbbbaaabbabbbbbbbbbabaaaaaabbbbbbbbaaaaaaabbbbbbbbbaaabbbbbbbbaaaaaaaa
3
```

**Expected output**

```
b3a7b4a9b5a4ba3bba4b9a6b8aabba4ba9b5a8b8ab5a9b6a5b6ab9ab6a5b6a3bbab9aba6b8a7b9a3b8a8
```

</details>

<details>
<summary>Test 09</summary>

**Input**

```
dddddddddddbbbbbbdddaaaaaaaaaaadddcccccccccccccdddcccccaaaaaaaaaaaaaaadddddddbbbbbcccccbbbaaaaaaaaccccccddddddddddccccccaaaaaaaaaaabbbbbbbaaaaaaaaaaabbbbbbcccccccddddddaaaddddddddddddbbbbbbdddddddddddddddbbbbbbbbbdddddddddddccccccccccccddcddddddbbbbbbbbbbbccccccccccaaaaaaaaaaacccccccccccccccbbbbbaaaaaaaaaabbbbbbbbbbddddddddddddddbbbbccccccbbbbbbbbbccaaaaaaaaaaaaaaccccdddddddbbbbbbbbbaaaaaaaaaabbbbbdddddddddddddddbbbbbaaabbbbbbbbbbbbbbddddddddddddddaaaaaaabbbbbbbbdddddddddddddaaaaaaaaaaddddddbbbbbbbbbbbbbbaaaaaaaaabbbbbbbbbbbbbbaaaaaaaaaaaaaaabbbbbbbbbbbbbbbcccccccccbb
3
```

**Expected output**

```
d11b6d3a11d3c13d3c5a15d7b5c5b3a8c6d10c6a11b7a11b6c7d6a3d12b6d15b9d11c12ddcd6b11c10a11c15b5a10b10d14b4c6b9cca14c4d7b9a10b5d15b5a3b14d14a7b8d13a10d6b14a9b14a15b15c9bb
```

</details>
