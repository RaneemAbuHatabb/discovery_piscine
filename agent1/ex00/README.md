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