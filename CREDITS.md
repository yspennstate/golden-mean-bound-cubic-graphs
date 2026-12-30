# Credits

## Question
Grimmett and Li, Cubic graphs and the golden mean, Discrete Math. 343 (2020) 111638, Question 1.1, where it
is referred back to their paper Bounds on connective constants of regular graphs, Combinatorica 35 (2015)
279-294. It is Question 3.4 of their survey Self-avoiding walks and connective constants. The question is
asked for vertex-transitive simple cubic graphs.

## Results used
| source | what | where |
|---|---|---|
| Hammersley 1957; Grimmett and Li 2015, Theorem 3.1 | the connective constant of a quasi-transitive graph | introduction, Corollary 6.1 |
| Lyons 1990 | branching number | Corollary 6.1 |
| Shmalo, spanning trees, proof of Corollary 1.2 | infinite simple vertex-transitive graphs have at least Delta leaving edges | Section 6 |

The proof of Theorem 1.1 uses no published theorem.

## Results used for comparison
- Shmalo, minimum connective constant, Theorem 1: mu >= phi for cubic vertex-transitive graphs, the ladder
  the only case of equality, and mu >= 184/113 otherwise.
- Shmalo, spanning trees, Theorem 1.1: (Delta/2)^n under the same hypothesis; (3/2)^n at degree 3.
- Shmalo, square replacements, Theorems 1.1 and 1.2.
- Grimmett and Li, Fisher transformation, Electron. J. Combin. 20 (2013) P47, Theorem 1.
- Grant and Li, arXiv 2601.12571: other local transformations.
- Grimmett and Li 2015, Section 4: quasi-transitive cubic graphs with mu = 1.
- Jackson 1986: the circumference exponent log_2 phi. Taken from the introduction of Liu, Yu and Zhang
  (arXiv 1708.08865); Jackson's paper itself was not opened.

## Statements
| statement | status | found by |
|---|---|---|
| Theorem 1.1 | not found in the literature searched; for vertex-transitive graphs mu >= phi was already proved | agents running OpenAI's Codex |
| Proposition 2.5 and its induction | new | agents running OpenAI's Codex |
| Lemma 4.1, the added cycle | new | agents running OpenAI's Codex |
| Lemma 6.2, replacement by cycles | elementary | written with the text, by an agent running Claude |
| Proposition 6.3, the ladder | the value for the ladder is classical | upper bound for the ladder: Codex agents; triangles at arbitrary vertices: Claude |
| Proposition 6.4, two leaving edges | example | agents running OpenAI's Codex |

The proofs were derived again by two further agents running Claude. No person has refereed them and no
formal proof system was used.

## Search for earlier work, 30 December 2026
Web and arXiv searches for: the golden mean and connective constants of cubic graphs without finite cuts of
two edges; the status of the Grimmett-Li question; paths in 3-connected cubic graphs and the golden ratio;
the branching number of the tree of self-avoiding walks; unimodular cubic graphs. The golden-mean bound was
found for vertex-transitive and quasi-transitive classes with further structure. No statement for all cubic
graphs under the hypothesis of Theorem 1.1, and no measure on rays, was found. A search does not prove that
there is none.
