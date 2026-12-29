# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

## System Prompt Observations

**Test A result (everything in one message):**
Alice Martin is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. That mix suggests she could both create search-focused content and coordinate its delivery, making her a possible fit for content marketing, SEO or marketing coordination and management roles.

Before shortlisting, I'd want to confirm her recent job titles and employers, measurable results (such as organic traffic or conversion growth), the size of any projects or teams she has led, and the tools she uses.

**Test B result (with system prompt):**
Alice Martin is a marketing professional with 5 years of experience. Her core skills include SEO, copywriting, and project management.

**Why the system prompt approach is more reliable:**
Separating the system prompt from the user message establishes fixed boundaries for role, length, and tone before processing any candidate data. In Test A, the AI added unsolicited opinions and follow-up questions, whereas Test B strictly followed the ATS constraints (plain text, concise, no extra commentary). When summarizing dozens of CVs, this guarantees consistent, predictable, and machine-readable outputs every time.

## Chosen Approach
Separating the system prompt from the user prompt kept the ATS summary concise, plain-text, and free of extra commentary. Using fixed system instructions makes repeated CV processing consistent and easier to parse across many candidates.

---

## Format Tests

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience in the role and a Bachelor in Business Administration.
STRENGTHS: She brings conflict resolution skills, familiarity with CRM tools, and fluent English, a relevant mix for leading customer-facing teams.
- WATCH OUT: There is no information on team size, measurable results (such as CSAT or resolution times), or which CRM platforms she has used.

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
- Sophie Bernard is a customer support professional with 3 years of experience as a customer support manager.
- Her key strengths include conflict resolution and proficiency with CRM tools.
- She is fluent in English.
- She holds a Bachelor's degree in Business Administration.

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

Result:
SHORTLIST: Sophie Bernard is a strong candidate for customer-facing roles (assuming that is the opening, as no job description was provided), with 3 years as a customer support manager, skills in conflict resolution and CRM tools, fluent English, and a Bachelor's degree in Business Administration.

**My recommendation to the hiring committee:**
I recommend Format A (labeled fields) because consistent field names make candidate summaries easy for both humans to scan and ATS software to parse reliably. It also highlights missing information under `WATCH OUT`, which helps the committee prepare better interview questions.

## Chosen Format
```text
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

---

## First Card Prompts

**System prompt used in profile.py:**
You are an HR recruiter at a tech company using ATS software. Respond in plain text only (no Markdown, no HTML tags, no extra commentary). Use exact ROLE, SKILLS (up to 3 bullets), and VERDICT (one sentence) fields, and mark missing info as "Not provided".

**User prompt template used in profile.py:**
Candidate profile: {candidate_profile} — Produce the card summary using the required structure.

**What would happen without the system prompt:**
Without the system prompt, the model would vary its formatting, include extra commentary, or exceed the three-bullet cap across runs. That inconsistency would break the card layout and make automated ATS extraction unreliable.

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)
