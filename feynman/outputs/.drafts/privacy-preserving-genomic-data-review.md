# Adversarial quality review — *Privacy-preserving genomic data: literature review*

## Summary
The review argues that genomic privacy cannot be reduced to removal of direct identifiers; it separates disclosure through access, computation, and released outputs, then maps DP, MPC/HE, federated analysis, TEEs, and governance to those layers. Its strongest evidence is deliberately qualified: the attack papers are presented as assumption-bound demonstrations, and the secure-GWAS results are framed as workflow- and threat-model-specific.

Against the supplied primary-evidence ledger, the central descriptions of Homer, Gymrek, Beacon attacks, Cho et al. (2018), Blatt et al., and Cho et al. (2025) are materially consistent. I found no FATAL contradiction or clear misattribution in those core result claims. The main revision risk is that a review claiming a literature-level consensus and research agenda is supported by a selective subset of the available primary ledger, with several uncited or over-broad synthesis claims.

## Strengths
- [S1] The review avoids turning attack demonstrations into universal re-identification rates: “These studies establish attacks under their respective assumptions; they do not estimate a universal re-identification rate for biobanks.” This is consistent with the limitations recorded for the attack studies.
- [S2] The statement that Cho et al. (2018) use a semi-honest, non-colluding model and the distinction between confidential computation and output privacy are appropriately evidence-bounded.
- [S3] The direct scale claims are numerically restrained: 20,679 participants and an 80-day extrapolation for Cho et al. (2018), and a 410,000-participant UK Biobank experiment for Cho et al. (2025), match the supplied ledger.

## Weaknesses
- [W1] **MAJOR — selective evidence base is presented as field-level coverage.** The draft’s scope promises “primary computational studies,” but its protection table cites only a small subset of the primary computational ledger. In particular, the ledger already records directly relevant comparative or federated studies (Bonte et al.; Froelicher et al.; Wu et al.; Harmanci et al.) that are absent from the cited review. This makes the later “Consensus,” “Disagreements,” and cross-system benchmark discussion read more comprehensive than its evidence base. **Repair:** either add those primary studies with narrowly supported claims, especially the direct HE/MPC comparison and federated-system studies, or change the scope and headings to state that the text is a selected illustrative review rather than a literature-level synthesis.
- [W2] **MAJOR — the risk taxonomy and proposed attack suite outrun cited evidence.** The cited attacks support membership, linkage/surname, Beacon, and familial-search risks, but the review gives “phenotype” inference equal status without a source that demonstrates it. It also calls for “reconstruction attacks” even though no reconstruction study is cited or described. These are consequential categories because they determine the recommended evaluation protocol. **Repair:** cite primary studies for each added risk category, or limit the taxonomy and experiment recommendation to the attacks actually reviewed; alternatively label the additional categories explicitly as uncited design considerations rather than literature-supported conclusions.
- [W3] **MAJOR — biobank-scale feasibility is a single-study anchor.** The executive summary and scaling section foreground Cho et al. (2025) as biobank-scale evidence. The text cautions that cross-paper comparisons are difficult, but it does not explicitly say that this practical feasibility claim rests on one paper, nor does it use the other federated studies in the supplied ledger to delimit what is independently supported. **Repair:** say explicitly that the 410,000-participant result is a single-paper reported benchmark; retain its stated setup caveat; and add the other ledgered federated results only as non-equivalent corroborating examples, not as a pooled performance claim.
- [W4] **MINOR — one governance recommendation is cited as though official policies establish the full technical bundle.** NIH/GA4GH guidance can support the governance framing, but the cited policy references do not, on the face of the draft, demonstrate that the complete combination of consent restrictions, vetting, authentication, auditing, secure infrastructure, release minimization, and an adversary-model-selected method is a validated operational package. **Repair:** mark this as the review author’s synthesis and cite each policy only for the specific governance principle it states; do not present the bundle as an empirically established result.
- [W5] **MINOR — the verification note is draft-provenance material, not reader-verifiable scholarship.** It reports transient fetch failures and an earlier “Mendelsohn” attribution that is not visible elsewhere. The claims about what was cross-checked are not themselves documented with a reproducible audit record in the review. **Repair:** remove this section from the publication text, or replace it with a concise methods note identifying which sources were checked at full text versus abstract/record level, without tool-status history or invisible draft corrections.

## Questions for Authors
- [Q1] What inclusion/exclusion rule selected the computational studies in the table, given that the supplied primary ledger contains directly relevant omitted studies?
- [Q2] Is “attribute … inference” intended to include phenotype inference? If so, which cited primary result supports it under what release and adversary model?
- [Q3] What exact outputs, update metadata, and attacker auxiliary information would be in scope for the proposed “attack-calibrated” benchmark?

## Verdict
**Not safe to publish as-is; conditionally safe after the MAJOR repairs.** No FATAL result-level error was found in comparison with the supplied evidence ledger, and the core attack/computation distinction is sound. However, the review should not make literature-wide consensus, evaluation, or deployment recommendations until it either broadens citation coverage or narrows its claims to the selected evidence. Confidence: **0.82**.

## Revision Plan
1. Resolve [W1] before publication: add or explicitly exclude the ledgered comparative and federated studies, then revise “consensus” language to match the resulting scope.
2. Resolve [W2]: align the risk taxonomy and proposed attack suite exactly with cited evidence, or add direct citations for phenotype and reconstruction claims.
3. Resolve [W3]: recast the 2025 result as one reported benchmark and avoid any implication of independently established biobank-scale generality.
4. Resolve [W4] and [W5]: label policy-derived operational advice as synthesis, and remove or convert the verification note to a reproducible source-method note.

## Inline Annotations

> “This review uses demonstrated attack papers, primary computational studies, and official NIH/GA4GH policy pages.”
**[W1] MAJOR:** This scope wording implies broad primary-study coverage, but the supplied ledger includes relevant computational studies not cited in the review (including a direct HE/MPC comparison and additional federated systems). Add them or call this a selected evidence review.

> “Attribute and kinship inference: inferring phenotype, ancestry, or relatives from genomic or linked information.”
**[W2] MAJOR:** The cited attack set supports relative/identity and membership pathways, but no cited study in this review is identified as evidence for phenotype inference. Cite a direct study or split phenotype inference out as an uncited threat-model consideration.

> “For every proposed release or federated service, pre-register membership, linkage/kinship, and reconstruction attacks matching plausible auxiliary data”
**[W2] MAJOR:** “Reconstruction attacks” appear without a supporting study or prior definition. This converts an unsupported category into a universal evaluation requirement. Either cite and define the relevant attack model or restrict the recommendation to attacks reviewed here.

> “Cho et al. (2025) report biobank-scale experiments that include a 410,000-participant UK Biobank cohort.”
**[W3] MAJOR:** The factual attribution matches the ledger, but this is a single-paper scale result. State that explicitly and do not let it function as general evidence that secure/federated genomic analysis is biobank-scale in the field.

> “A defensible operational approach combines governance and technical safeguards: consent and data-use restrictions, vetted access, authentication and auditing, secure infrastructure, minimized releases, and a method selected for a stated adversary model.”
**[W4] MINOR:** This is a reasonable synthesis, but the two policy citations are not shown to establish this entire package or its effectiveness. Label it as the review’s operational recommendation and attach citations to the individual policy-supported elements.

> “The GA4GH policy URLs resolved to the named policy pages. The following direct URLs were blocked or not fully rendered by the available content fetcher…”
**[W5] MINOR:** This is non-reproducible tooling history rather than substantive literature-review content. Remove it, or replace it with a reader-facing source-verification method that does not depend on a particular fetcher or earlier draft history.

## Sources
- https://www.ga4gh.org/product/data-privacy-and-security-policy/
- https://www.ga4gh.org/product/data-security-infrastructure-policy/

```acceptance-report
{
  "criteriaSatisfied": [
    {
      "id": "criterion-1",
      "status": "satisfied",
      "evidence": "Wrote a concise adversarial review with classified findings, concrete repairs, a publication-safety decision, and residual risks."
    }
  ],
  "changedFiles": [
    "outputs/.drafts/privacy-preserving-genomic-data-review.md"
  ],
  "testsAddedOrUpdated": [],
  "commandsRun": [],
  "validationOutput": [
    "Compared the cited review against the supplied primary-evidence ledger and inspected the two cited GA4GH policy pages for the policy wording used in the review."
  ],
  "residualRisks": [
    "NIH policy page could not be fetched in this audit; its generic governance use was not treated as independently verified here.",
    "No independent replication, code audit, or recalculation of any reported study metric was performed."
  ],
  "noStagedFiles": true,
  "diffSummary": "Created only the requested review artifact; did not modify the cited draft or primary ledger.",
  "reviewFindings": [
    "no fatal claim-level contradiction found against the supplied ledger",
    "major: literature-wide synthesis is selectively sourced",
    "major: phenotype and reconstruction attack categories lack direct coverage",
    "major: biobank-scale feasibility is anchored to one study"
  ],
  "manualNotes": "Publication is conditionally safe only after the identified major citation-scope and claim-scope repairs."
}
```