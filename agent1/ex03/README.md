# Exercise 00: Two Layers, One AI

## System Prompt Observations

### Test A (Everything in one message)
**Prompt:**
> You are an HR recruiter. Summarize this candidate:
> Name: Alice Martin. 5 years in marketing.
> Skills: SEO, copywriting, project management.

**Result:**
Alice Martin is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. That mix suggests she could both create search-focused content and coordinate its delivery, making her a possible fit for content marketing, SEO or marketing coordination and management roles.

Before shortlisting, I'd want to confirm her recent job titles and employers, measurable results (such as organic traffic or conversion growth), the size of any projects or teams she has led, and the tools she uses.

### Test B (System prompt + User message)
**System Prompt:**
> You are an HR recruiter at a tech company that uses ATS software.
> You write concise, structured candidate summaries.
> Respond in plain text, 3 sentences maximum.
> Never add greetings, opinions, or extra commentary.

**User Message:**
> Name: Alice Martin. 5 years in marketing.
> Skills: SEO, copywriting, project management.
> Write a summary.

**Result:**
Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

### Key Takeaway
Using a dedicated system prompt prevented extra commentary and opinions, keeping the output concise, plain-text, and consistent for ATS processing.

---

# Exercise 01: Format as a Constraint

## Format Tests

### Format A — Labeled fields (ATS-friendly)
**System prompt:**
> You are an HR recruiter. Always respond using these exact fields:
> PROFILE: [one sentence]
> STRENGTHS: [one sentence]
> WATCH OUT: [one gap or missing information]
> Never add anything outside these three fields.

**Result:**
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience in the role and a Bachelor in Business Administration.
STRENGTHS: She brings conflict resolution skills, familiarity with CRM tools, and fluent English, a relevant mix for leading customer-facing teams.
- WATCH OUT: There is no information on team size, measurable results (such as CSAT or resolution times), or which CRM platforms she has used.

### Format B — Bullet list
**System prompt:**
> You are an HR recruiter. Always respond with a bullet list only.
> No introduction, no conclusion.
> Each bullet is one sentence maximum.

**Result:**
- Sophie Bernard is a customer support professional with 3 years of experience as a customer support manager.
- Her key strengths include conflict resolution and proficiency with CRM tools.
- She is fluent in English.
- She holds a Bachelor's degree in Business Administration.

### Format C — One-line verdict
**System prompt:**
> You are an HR recruiter. Respond with exactly one sentence.
> Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**
SHORTLIST: Sophie Bernard is a strong candidate for customer-facing roles (assuming that is the opening, as no job description was provided), with 3 years as a customer support manager, skills in conflict resolution and CRM tools, fluent English, and a Bachelor's degree in Business Administration.

### Recommendation
I recommend **Format A (labeled fields)** because fixed field names make the summaries far more reliable for ATS software to parse automatically than bullet lists or prose sentences. In addition, the `WATCH OUT` field surfaces missing details immediately, giving the hiring committee a clear comparison structure across all candidates.

---

# Exercise 02: First Card in Code

## Template Difference
`USER_PROMPT_TEMPLATE` uses a `{candidate_profile}` placeholder so `profile.py` can inject each record from `candidates.txt` dynamically, unlike a static `USER_PROMPT` in `article.py` that stays fixed per run. This makes it practical to process multiple candidates with the same rules and consistent structure.

---

# Exercise 03: Three Profiles, One Format

## Format Robustness
- **Candidate that broke format / edge case:** Candidate 3 (`unknown`) exposed edge-case handling; in `Labeled Format`, it echoed `unknown - unknown` in `ROLE` instead of normalizing to `Not provided`, while `SKILLS` used `Not provided`.
- **Handling the incomplete profile:** Enforced an explicit rule against guessing or inventing facts, requiring `Not provided` for missing skills and stating the incomplete data in `VERDICT`.
- **Adapting for the prose version:** Replaced labeled fields and bullet rules in `SYSTEM_PROMPT_PROSE` with negative constraints banning labels, colons, lists, and HTML/Markdown while preserving the core summary facts across all three candidates.