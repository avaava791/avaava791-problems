# The avaava791 Problems / avaava791 問題集

**100 New Open Problems / 新しい未解決問題100選**

作者 / Author: [avaava791](https://github.com/avaava791)

素数トーラス予想から始まる、組み合わせ論・整数論・離散幾何・グラフとゲームの新しい未解決問題100問です。
どの問題も、短く言えて、小さい場合はコンピュータで確かめられ、一般の場合はまだ誰も解いていない（と私が調べた範囲では思われる）ものを選びました。

A collection of 100 new open problems in combinatorics, number theory, discrete geometry, and graphs & games, starting with the **Prime-Sum Torus Conjecture**. Each problem is short to state, checked by computer in small cases, and (as far as my searches found) not previously posed.

---

## 1番: 素数トーラス予想 / Problem 1: The Prime-Sum Torus Conjecture

> R, C を偶数とする。上下・左右の端がつながった R×C の盤に 1, …, RC を1つずつ置き、上下左右に隣り合う2数の和をすべて素数にできるか。
> **予想:** 2×4 と 4×4 を除いて、いつでもできる。

> Let R, C be even. Place 1, …, RC on the R×C torus so that every pair of horizontally or vertically adjacent numbers sums to a prime.
> **Conjecture:** this is possible for all even R, C except 2×4 and 4×4.

Verified by SAT for every even size up to 20×20. The torus contains a Hamiltonian cycle, so the conjecture implies the prime circle theorem (Filz's problem, proved for large n by She, arXiv:2609.19114).

## 中身 / Contents

| ファイル / File | 内容 / Description |
|---|---|
| `problem_list.md` | 100問の一覧（問題文と予想）/ list of all 100 problems with statements and conjectures |
| `problem_book.md` | 全文：計算データ、関連する既知の結果、既出チェックの記録 / full text with data, related results, and prior-work searches |
| `data/` | 計算に使ったプログラムと出力 / programs and raw outputs used for the computations |

各問題には次がついています / Each problem includes:
- 問題と予想 / statement and conjecture
- 計算データ（全探索か、探索で見つけただけかを区別）/ computational evidence (exhaustive vs. heuristic is marked)
- 関連する既知の結果と出典 / related known results with sources
- 既出チェックの記録と「新しさの見立て（高・中・低）」/ prior-work search log and a novelty rating (high / medium / low)

## 正直な注意 / Honest caveats

- 「新しい」とは、arXiv・OEIS（GitHub上の写しを含む）・パズル集・GitHub などを調べた範囲で見つからなかった、という意味です。既出でないことの保証ではありません。
  "New" means only that my searches of arXiv, OEIS (partly through mirrors), puzzle collections and GitHub did not find it. It is not a guarantee.
- 問題づくり、計算、文献調査には AI（Anthropic の Claude）を使いました。計算結果の一部は別のプログラムで検算していますが、すべてではありません。
  AI (Anthropic's Claude) was used to create the problems, run the computations and search the literature. Some results were re-checked independently; not all were.
- 「解なし」の結果のうち SAT ソルバーによるものは、証明書を保存していません。
  "No solution" results obtained by SAT solvers are not accompanied by proof certificates.

## 既出の情報・解決の報告を歓迎します / Reports welcome

この中の問題がすでにどこかで出されていた、あるいは解けた、という情報があれば Issue で教えてください。既出が分かった問題は出典を明記して印をつけます。

If you know that a problem here appeared earlier, or you solve one (fully or partly), please open an Issue. Problems found to be known will be marked with the source.

## 引用 / How to cite

`CITATION.cff` を参照してください。/ See `CITATION.cff`.

個々の問題は「avaava791 問題集 第N問」と番号で引用できます。/ Individual problems can be cited by number, e.g. "avaava791 Problem #1 (the Prime-Sum Torus Conjecture)".

> avaava791, *The avaava791 Problems: 100 New Open Problems*, version 2.0 (2026). https://github.com/avaava791/avaava791-problems

## ライセンス / License

- 文章（問題集）: CC BY 4.0
- プログラム（`data/`）: MIT License
