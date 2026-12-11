A face-image starter project for constrained stochastic attention
Jeffrey D. Varner, Cornell University, December 2026

Purpose
A standalone student-facing exercise for building intuition about constrained
sampling. The proposal introduces the project question, develops the
mathematics and five pseudocode algorithms, and describes the proposed
studies, reference calculations, and diagnostics. This is a proposed
protocol, not a report of completed face experiments.

Files
  main.tex                  Editable proposal and technical guide
  sa-faces-starter.pdf      Compiled proposal
  abstract.txt              Plain-text abstract, also input directly by LaTeX
  Makefile                  Rebuild and check commands
  check_outputs.py          PDF, LaTeX, and abstract checks
  LICENSE                   MIT License

Build
  make
  make check
Requires XeLaTeX, latexmk, Python 3, pdfinfo, and pdftotext.
Intermediate outputs go in build/. The PDF is also copied beside main.tex.

Abstract
abstract.txt is the single source of the abstract and contains only plain text.

Mathematical scope
The prior is the norm-corrected whole-image stochastic attention energy at
temperature 1/beta. The constraint acts through a glasses score, the logit of
an L2-regularized logistic regression classifier fitted to hand labels. The
score is a weighted sum of the pixels plus a constant. The three cases are no
constraint, a quadratic penalty on the score, and a nonconvex quartic penalty
on the score. The claim that the quartic target is not exactly a finite
Gaussian mixture model (GMM) applies to positive constraint strength, finite
memories, positive within-component variance, nonzero classifier weights, and
the full unrestricted real pixel space. It does not exclude GMM approximation.

The one-dimensional reference distribution of the glasses score is available
by design. It avoids making high-dimensional Markov chain Monte Carlo the only
source of truth, and it does not imply that the Metropolis-adjusted Langevin
algorithm is the best sampler for this low-rank constraint. Raw samples are
scored without clipping or an attention denoising readout.

References were checked against publisher and arXiv records on
December 11, 2026.
