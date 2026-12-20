# Erdős 593: classification, finite structure and quantitative questions

On Hexagon · [Obligatory triple systems](https://hexagonmath.org/2611.00563v1) · [Companion repository](https://github.com/SamPetkov/Erdos593-formalization)

<!-- mathematical-illustration -->
## Why is a ring of six triples unavoidable but a ring of five avoidable?

Color the vertices of a collection of triples. Suppose that even with a countably infinite supply of colors, some triple always ends up all one color. Which finite patterns must appear in every such collection? Erdős Problem 593 asks for a description of these **obligatory** patterns.

Give each edge of a pentagon or a hexagon its own third vertex to make a triple. For these rings, the deciding test is whether two colors can alternate around the original corners. Only the hexagon passes. Eric Li posted the first complete proof of the classification. [Samuil Petkov’s manuscript](review/2026-10-13-readability/erdos593_obligatory_triple_systems.tex) gives an alternative proof verified in Lean 4 and studies how obligatory systems can be assembled from smaller pieces.

![A pair of rings with one private point per triple. Alternating colors on the shared vertices clash on the fifth edge and agree after six steps.](docs/intuition/motion.gif)

Each shaded region is one triple, and the colors test only the cycle of shared vertices, leaving each private vertex uncolored.

[Reproduce the animation](docs/intuition/make_motion.py)
<!-- /mathematical-illustration -->

## Current author-review draft and mathematics

The [current manuscript source](review/2026-10-13-readability/erdos593_obligatory_triple_systems.tex)
includes the finite structural extensions and restricted entropy/density
comparisons. The [13 October readability review](review/2026-10-13-readability/README.md)
records six prose-only changes and preserves every proof, equation and citation.
The [59-page current-draft PDF](review/2026-10-14-publication-recovery/erdos593_author_review.pdf)
was compiled from that exact source on 14 October 2026. The
[build and integration record](review/2026-10-14-publication-recovery/README.md)
records source integrity, resolved references and citations, and rendered-page
inspection. This is an author-review preview; the unrestricted density theorem
remains open. The repository-root PDF below is the historical classification
release.

The checked analytical coverage includes
[full ordered common-power density for rank at most two](review/2026-10-11-direction-audit/rank-two-ordered-density.md).
It retains arbitrary positive original masses and the actual nonnegative
Markov root. The new [compatible block substitution theorem](review/2026-10-11-direction-audit/compatible-block-density.md)
extends independently paid roots to connected mixed-spectrum hosts of
arbitrarily large active rank. It retains the full local and macro densities,
including an explicit concentrated-family credit. A separate
[two-level spectral theorem](review/2026-10-11-direction-audit/two-level-colored-density.md)
pays six independently chosen positive edge lengths for nonsingular
positive-semidefinite nonnegative Markov operators with at most two distinct
positive centered eigenvalues, of arbitrary multiplicity. Its zero-mode
extension requires a nonnegative spectral range projection. General roots
need not have that structure. The new
[cubic-orthogonality theorem](review/2026-10-11-direction-audit/cubic-sector-density.md)
allows arbitrarily many spectral rates and a signed range projection when
mixed third moments vanish between the stated spectral blocks. Flat blocks
permit six independent positive edge lengths; flat or two-dimensional blocks
permit the original ordered lengths. Nonuniform coordinate-refreshing roots
give explicit examples. Mixed cubic interactions in general roots remain
unpaid, so unrestricted density is still open; the new
entropy/density material has no accepted Lean implementation. See the
[research overview](review/2026-10-11-direction-audit/README.md) for exact
coverage and the [consolidation record](review/2026-10-13-consolidation/README.md)
for the preserved historical drafts.

## Verified classification release

**Author:** Samuil Petkov  
**Historical root-manuscript revision:** 21 July 2026

This repository contains an alternative proof of the finite classification in
Erdős Problem 593 and a complete Lean 4 formal verification of the proof
implementation presented here.

Eric Li's preprint, posted on 23 June 2026, contains the first publicly posted
complete proof of the classification. It also introduces the complete-rank
one-apex sequence lift and exact bridge-trace architecture used in the negative
half of the theorem. This repository makes no competing priority claim for the
classification or those ingredients. The manuscript cites Li at the points
where the one-apex lift, bridge-trace, selected-incidence, quotient-forest, and
running-intersection architecture is used.

The present implementation differs in its detailed organisation: it gives
explicit direct proofs of the positive expansion atoms and closure statements,
uses a base-fibre and support-incidence formulation of the finite trace theorem,
invokes the older Erdős--Hajnal high-odd-girth theorem in the written proof, and
supplies a complete machine-checked Lean development of this implementation.
The Lean project is not a line-by-line formalisation of Li's manuscript.

## Main theorem

For every finite triple system `F`, the checked public endpoints are

```lean
F.IsObligatory ↔ F.isolatedReduction.Intrinsic
F.IsObligatory ↔ Constructible F.isolatedReduction
```

The intrinsic predicate consists of linearity, a bridge incident with every
hyperedge-node of the Levi graph, and even length of every Berge cycle. The
constructive class is generated from private-vertex expansions of finite
bipartite graphs and finite edgeless systems under finite disjoint unions and
one-point amalgamations.

## Historical classification-release files

- `erdos593_obligatory_triple_systems.tex` — canonical A4 `amsart` source.
- `erdos593_obligatory_triple_systems.pdf` — compiled manuscript.
- `erdos593_obligatory_triple_systems.md` — readable Markdown version.
- `arxiv/Erdos593_arxiv_source.zip` — submission-ready source archive containing only `main.tex`.
- `references.bib` — bibliography maintenance file.
- `SOURCE_LEDGER.md` — source, priority, and proof-dependency record.
- `REVISION_NOTES.md` — record of the attribution and release-readiness revisions through 21 July.
- `formalization/` — complete Lean project and generated one-file source closure.

The manuscript uses numeric citations, A4 paper, one-inch margins, standard AMS
theorem environments, embedded fonts, and populated PDF metadata. The visible
institutional address and email are intentionally omitted.

## Build

```bash
./build.sh
cd formalization
python scripts/generate_self_contained.py --check
lake env lean Erdos593.lean
lake env lean Erdos593SelfContained.lean
```

See `formalization/SELF_CONTAINED_BUILD.md` for exact scope and verification
instructions, and `formalization/PROVENANCE.md` for the relationship between the
formalised proof and Li's preprint.

## AI-use and provenance statement

OpenAI's GPT-5.6 Pro through ChatGPT and Aristotle were used for proof
development, adversarial checking, editorial restructuring, and Lean
formalisation. The author began developing the argument before becoming aware
of Li's preprint. During substantial stages the models were instructed to work
without further internet access after initial source retrieval, but that
instruction is not an auditable guarantee of informational independence.
Accordingly, neither the manuscript nor this repository claims full
informational independence. Samuil Petkov is the sole named author and accepts
responsibility for the mathematics, citations, attribution, and conclusions.

## License

Original repository material is licensed under CC BY 4.0. Third-party results
and references retain their own rights and attribution requirements.

## Manuscript synchronization

For the historical classification release,
`erdos593_obligatory_triple_systems.tex` is the authoritative manuscript
source.  The current author-review draft linked above is separate and must
not be processed by this older release pipeline.  The root PDF and Markdown
file, the `arxiv/main.*` mirrors,
`Erdos593_revised.tex`, and `arxiv/Erdos593_arxiv_source.zip` are deterministic
generated artifacts.  The arXiv ZIP contains only `main.tex`, since the
bibliography is embedded in that file.  Regenerate everything with:

```bash
python scripts/sync_manuscript_artifacts.py
```

CI reruns the same synchronization and fails when a committed mirror differs
from the historical release TeX source. The synchronization script does not
modify the Lean formalization. Markdown generation is pinned to Pandoc 3.1.3; set the
`PANDOC` environment variable to a compatible executable when another version
is first on `PATH`.
