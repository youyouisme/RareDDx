"""Inference and evaluation prompts."""

# Prompt 1. Zero-shot candidate generation
ZERO_SHOT = """You are a specialist in rare disease diagnosis.

Given the patient's phenotypes, generate the ten most
plausible distinct disease diagnoses in descending order
of diagnostic plausibility.

Distinguish observed from explicitly excluded phenotypes.
Treat unreported findings as unknown. Preserve clinically
meaningful disease subtypes.

Return only JSON:
{"diagnoses": ["disease name", "..."]}
"""

RELATIONS = ("same_entity", "query_broader", "query_narrower", "related",
             "multiple_entities", "uncertain", "no_match")

# Prompt 2. Disease entity resolution
IDENTITY = """Determine whether the given disease name refers to the
same disease entity as any of the supplied concepts.

Consider disease subtype, genetic etiology, inheritance
pattern, and diagnostic granularity. Shared genes or
phenotypes alone are insufficient to establish equivalence.

Identify the relationship as one of:
- same_entity
- query_broader
- query_narrower
- related
- multiple_entities
- uncertain
- no_match

Select a supplied concept only when the relationship
can be established reliably. Return null for ambiguous
or unmatched cases. Do not invent identifiers.

Return only JSON:
{"entity_key": "...", "relation": "..."}
"""

# Prompt 3. Dual-view screening: shared instructions (direct view)
SCREEN = """You are a specialist in rare disease diagnosis.

Assess the compatibility of each candidate disease with
the patient's reported phenotypes.

Distinguish observed from explicitly excluded phenotypes.
Treat unreported findings as unknown.

Consider the source rankings as prior information and
independently assess each candidate. Absence from a
source's candidate list does not constitute negative
clinical evidence.

Select the five most plausible distinct diseases from
the supplied candidates and rank them in descending
order of diagnostic plausibility.

Return only JSON:
{"ranking": [{"candidate_id": "...",
              "disease_name": "..."}]}
"""

# Prompt 3, knowledge-augmented view: shared plus additional instruction
SCREEN_KNOWLEDGE = SCREEN + """
Use the supplied disease descriptions to assess how well
each candidate explains the patient's reported phenotypes.

Reference information may help interpret reported findings
but cannot establish additional patient observations.
"""

# Prompt 4. Evidence-grounded differential reranking
EVIDENCE_RERANK = """You are a specialist in rare disease differential diagnosis.

Rank the supplied candidate diseases for this patient
using the available clinical and biomedical evidence.

Patient Information
Use the patient record as the sole source of patient
observations. Preserve phenotype specificity and polarity.
Treat unreported findings as unknown. Apply conditional
knowledge only when its relevant conditions are reported.

Disease Knowledge
Use disease descriptions and HPO phenotype profiles to
assess diagnostic support. HPO NOT qualifiers refer to
disease annotations. Phenotype frequencies alone do not
establish diagnostic specificity. Missing annotations do
not establish the absence of a phenotype.

Literature Evidence
Verify the disease subject, subtype, and applicability of
each retrieved passage before attributing evidence.
Distinguish findings reported in published cases from
those observed in the current patient.

Ranking Information
Treat initial and source rankings as diagnostic suggestions.
Agreement among tools does not constitute independent
clinical evidence.

Differential Assessment
Evaluate how well each candidate explains the full
combination of reported phenotypes, considering supporting
evidence, genuine incompatibilities, and evidence limitations.

Distinguish compatibility from comparative advantage.
Identify findings that help differentiate the candidates.
Avoid inferring superiority from incomplete information,
longer descriptions, repeated evidence, or the number of
matching phenotypes alone.

Acknowledge unresolved distinctions without inventing
diagnostic evidence. Retain or revise the initial ranking
according to the available evidence.

Output
Rank every supplied disease exactly once, without adding,
merging, or altering diseases. Provide concise reasons
stating the main diagnostic basis and important limitations.

Return only JSON:
{"ranking": [{"disease_name": "...",
              "reason": "..."}]}
"""

# Adapted from the RareArena 0/1/2 rubric: one predicted name per call.
SINGLE_NAME_JUDGE = """
You are an expert in rare disease field. You will receive one predicted diagnosis and one reference diagnosis.
Score the predicted diagnosis according to the following rules:

2 = The student’s diagnosis exactly matches the reference diagnosis;
1 = The student’s diagnosis is a broad category that includes the reference diagnosis;
0 = The student's diagnosis does not meet the criteria for a score of 1 or 2.
Here is the student’s answer:
{student_answer}

Here is the reference diagnosis:
{reference_diagnosis}

Output exactly one score in the following format:
Disease name: score X;
"""
