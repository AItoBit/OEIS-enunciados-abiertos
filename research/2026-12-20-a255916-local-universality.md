# A255916 — local universality of nine unlisted candidate triples

20 December 2026. Rows 334–335; partial written mathematical results, not complete refutations and not Lean-certified.

## Scope and evidence

The preceding scheduled batch ended with 31 of 371 exact certifications (20 proofs, 11 refutations), and the sequential checkpoint at row 99. This targeted continuation does not change that count or repeat the certified A217785 replay. The current and frozen A255916 files have identical blob 06313a004d2dd5d9116c486dfa2162fb35987e99.

Let P_s(x)=((s-2)x^2-(s-4)x)/2 for s>=3 and integral x. The exact target uses a signed index for the first summand and nonnegative indices for the other two.

[Upstream issue #9678](https://github.com/google-deepmind/formal-conjectures/issues/9678), by LautaroPetaccio, identifies eight unlisted heptagonal candidates (3,34), (3,35), (3,36), (3,37), (3,38), (3,40), (3,43), (4,38), surviving finite checks through 10^7, and the unlisted pentagonal candidate (3,57), surviving through 2*10^7. [Independent comment](https://github.com/google-deepmind/formal-conjectures/issues/9678#issuecomment-7880667303) by viftode4 reproduced the latter finite result. Credit those contributors for the finite evidence. No global universality proof follows from these searches. Do not rerun that finite range.

## Written result: no congruence obstruction

For each of these nine triples (s,j,k), for every positive integer M and integer t, there exist nonnegative integer representatives z,x,y with
P_s(z)+P_j(x)+P_k(y) congruent to t modulo M.
In fact the same holds for every triple containing P_3, 

Proof: first take an odd prime p. Because 2 is invertible modulo p^e, the polygonal polynomial can be treated as a quadratic over that ring. If p divides any leading numerator s-2, its corresponding polynomial reduces to x modulo p and has derivative 1 modulo p. Fix the other two coordinates to zero; every residue is represented and the selected variable lifts one p-adic digit at a time. Otherwise all three leading coefficients are units. Complete squares modulo p. For any nonzero field elements A,B, the sets {A u^2} and {t'-B v^2} each have size (p+1)/2, so they intersect for every t'. In the ternary sum choose the third square to be 0 or 1 so the remaining target t' is nonzero (the third coefficient is a unit). The first two square coordinates cannot then both be zero. This gives a representation with a nonzero derivative in at least one coordinate. Lifting that coordinate by a multiple of p^e corrects the next digit; the quadratic term in the increment vanishes modulo p^(e+1). Induction covers all odd prime powers.

For p=2, a triangular summand alone suffices: P_3(x+2^(e+1))-P_3(x)=2^e(2x+2^(e+1)+1). Starting from residues 0 and 1 modulo 2, this permits lifting any residue modulo 2^e to either residue above it modulo 2^(e+1). For the triple (7,4,38), use P_38(y)=18y^2-17y, which is the identity modulo 2 and has odd derivative; ordinary digit lifting works. The nine stated triples and all triples with a triangular summand are covered.

Finally P_d(x+2M)-P_d(x) is always divisible by M. At the 2-primary part choose representatives modulo 2^(e+1), and at the odd prime powers modulo p^e. Apply CRT to each coordinate separately and choose its least nonnegative representative. This preserves all congruences and even strengthens the required signed/nonnegative conventions. Hence no congruence obstruction at any modulus can exclude any of the nine candidate triples.

## The exact remaining global problem for (5,3,57)

Complete squares using u=6z-1, v=2x+1, w=110y-53. The original equality for n>=0 is equivalent to

    55*u^2 + 165*v^2 + 3*w^2 = 1320*n + 8647

with u congruent to -1 modulo 6, v positive odd, and w congruent to -53 modulo 110 and w>=-53. The lower bound on w matters: a theorem for signed generalized 57-gonal indices does not automatically prove the original mixed-domain conjecture. Negating w to repair a residue may break the nonnegative-index restriction. The remaining sufficient result is global representation in this specified quadratic coset with the bound on w for every n>=0. Proving it would refute the only-if direction of row 335 because (3,57) is not listed. The local result alone does not do so.

Related sources: Zhi-Wei Sun, [On universal sums of polygonal numbers](https://arxiv.org/abs/0905.0635); Fan Ge and Zhi-Wei Sun, [On some universal sums of generalized polygonal numbers](https://doi.org/10.4064/cm6742-3-2016). The latter's generalized-index results do not justify discarding the nonnegative restrictions here. No exact full proof was identified in the bounded search.

## Reproducible exact checks

The accompanying [Python script](2026-12-20-a255916-local-check.py) was executed with assertions enabled. Each of the nine triples represented every residue modulo each of 1024, 729, 625, 343, 1331, 169, 289 and 361. All 72 triple/modulus checks passed, with residue cardinalities equal to these moduli. This corroborates the local argument, not the global equality. No claim of novelty or formal certification.

## Verification and publication

Equipo IA 100 skill and group 09 were loaded: virtual checks 86 (exact signed/nonnegative quantifiers), 88 (prime-power lifting and the global obstruction), and 89 (separate written proof from Lean certification) were applied in one session. Lema dependency audit identified the global quadratic-coset representation as open. No independent agents or researcher participation is claimed. No new Lean compilation or axiom audit was performed.

Current upstream PROOFS.md was checked; the exact target is unchanged, and existing issue #9678 documents the same candidates. A bounded PR search returned the original addition #6426, not a complete proof. No duplicate or premature PR created; no upstream CI claimed. A217785 remains a separately certified external proof with attribution/publication review pending. Count remains 31/371; sequential checkpoint 99 preserved. No task schedule changed.
