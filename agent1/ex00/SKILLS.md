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
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
(paste here)

Result:
(paste here)

**Format B — Bullet list:**
System prompt used:
(paste here)

Result:
(paste here)

**Format C — One-line verdict:**
System prompt used:
(paste here)

Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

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
