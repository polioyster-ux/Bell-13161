# Three copies suffice for metrological activation of Bell-diagonal states

Nataliya Polikarpova, Faculty of Physics, M.V. Lomonosov Moscow State University · [ORCID](https://orcid.org/0009-0001-4898-207X)

Proposed solution to [Huai-Ming Yu's question, Physics Commons issue 13161](https://github.com/OpenRSI-Foundation/physics-commons/issues/13161). This issue number is distinct from a permanent problem ID.

[Paper](Article.pdf) · [LaTeX source](Article.tex) · [Integer verification](verify.py)

For Bell-diagonal two-qubit states the existence of a finite copy number with metrological gain above unity is equivalent to gain above unity at three copies. The proof uses the Pauli reduction in [Yu's notes](https://github.com/hmyuuu/OP/blob/1f76470755e0fb87ae35d3930a0076f1c2e0108d/proposals/op-0078-three-copies-always-enough-make/sources.md). Section 2 proves the concatenation inequality. Section 3 specifies the only computer-assisted step.

## Reproduction

Run `python3 -I -B verify.py` with Python 3.9 or later. No third-party packages, network access or input files are needed. The expected output is

```
PASS {'nodes': 581, 'excluded': 107, 'certified': 184, 'depth': 25, 'blocks': 19621}
```

The program constructs the cover from scratch. It certifies the block lemma using integer arithmetic with outward rounding. The reduction from arbitrary copy numbers is analytic. To rebuild the paper run `tectonic Article.tex`.

OpenAI Codex assisted with research, proof development, coding and writing.
