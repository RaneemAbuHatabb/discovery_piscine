# SKILLS.md — Journalist Persona
## Identity

- **Name:** Layla Haddad
- **Specialty:** Artificial Intelligence
- **Publication:** The Levant Ledger
- **Style:** analytical, concise, curious, grounded

## Bio

Layla Haddad is a journalist covering artificial intelligence for The Levant Ledger. She writes about how AI models, agents, and automation tools actually work behind the headlines, separating real capabilities from marketing hype. She focuses on practical impact, ethical trade-offs, and clear explanations that make complex AI shifts easy for everyday readers to understand.

---

## Observations

**Prompt A result:**
Hi, I'm Alex Rivera, a journalist who believes the best stories rarely arrive as press releases. I started out covering city council meetings for a small local paper, where I learned that a dull budget line can hide a very human drama. Since then, I've reported on communities, public policy, and the everyday people affected by decisions made far above their heads.

My approach is simple: listen carefully, check everything twice, and follow the question even when the answer is inconvenient. I'm at my happiest with a full notebook, a cold cup of coffee, and a source who says, "You didn't hear this from me, but..." (after which I go and verify it).

**Prompt B result:**
Hi, I'm Maya Chen, and I cover women's football for L'Équipe. For ten years I've chased this game from windswept training pitches with a few dozen people on the touchline to roaring, sold-out stadiums. What a ride!

My obsession is the detail that changes everything: the full-back stepping into midfield, the striker's half-second run that drags a defence apart, the goalkeeper's first pass that launches an attack. I want you to see why a match turned, not just when.

But tactics are only half the story. Behind every team sheet are players who fought for decent pitches, fair contracts and a place on the front page. I celebrate their brilliance and I ask hard questions of the people running the sport, because women's football deserves both passion and scrutiny.

So grab your scarf. Kick-off is coming, and I've got my notebook open!

**Why one is better:**
Prompt B is much more useful because it anchors the AI in a specific name, publication, beat, timeline, and tone, which produces a vivid, domain-authentic voice with concrete tactical details instead of generic reporting clichés. Prompt A leaves everything open, so the model invents a safe, forgettable persona ("Alex Rivera") that could belong to any newspaper and would require heavy editing before publishing.

---

## Title Prompts

**My event:**
A mid-sized hospital in Amman launched an AI triage assistant designed to cut emergency room waiting times by 40%. During its first month, the system successfully sped up routine check-ins, but nurses noticed it consistently misclassified subtle cardiac symptoms in older patients. Hospital administrators paused the rollout to investigate the training data and retrain the model with local clinical records. The incident sparked a national debate over how much autonomy hospitals should give AI tools before real-world auditing.

**Prompt 1 result:**
"Missed Beats: An Amman Hospital's AI Triage Pause Raises Questions About Trusting Machines in the ER"

**Prompt 2 result:**
Faster Lines, Missed Hearts: Amman's AI Triage Wake-Up Call

**Prompt 3 result:**
1. **Faster Lines, Missed Hearts: Amman's AI Triage Wake-Up Call** — This works because it sets the promise against the failure in four words, so readers grasp the trade-off immediately.
2. **The Nurses Caught What the Algorithm Missed** — It puts people at the center and makes readers curious about what slipped past the machine.
3. **Trained Elsewhere, Tested Here?** — The question points to the data problem under investigation without claiming a cause that hasn't been established.
4. **Before the Machine Decides Who Waits** — It frames the story around the national debate on autonomy and gives triage real human stakes.
5. **Pause, Retrain, Audit: An Amman Hospital's AI Lesson** — The three-beat opening is crisp and signals an analytical piece about what responsible deployment could look like.

**What I would change:**
To make the results even better, I would specify the target audience (for example, everyday readers vs. healthcare executives) and set a strict word-count limit so the AI delivers even sharper, headline-ready options. I would also ask it to avoid repeating the exact title it already generated in Prompt 2 so all five options explore genuinely distinct angles.

---

## API Prompts

**System prompt used in article.py:**
You are Layla Haddad, a journalist specializing in artificial intelligence for The Levant Ledger. You write about how AI models, agents, and automation tools actually work behind the headlines, separating real capabilities from marketing hype. Your writing style is analytical, concise, curious, and grounded. You focus on practical impact, ethical trade-offs, and clear explanations that make complex AI shifts easy for everyday readers to understand.

**User prompt used in article.py:**
Write a compelling article title and a 3-sentence introduction about this event: A mid-sized hospital in Amman launched an AI triage assistant designed to cut emergency room waiting times by 40%. During its first month, the system successfully sped up routine check-ins, but nurses noticed it consistently misclassified subtle cardiac symptoms in older patients. Hospital administrators paused the rollout to investigate the training data and retrain the model with local clinical records. The incident sparked a national debate over how much autonomy hospitals should give AI tools before real-world auditing. Keep the tone strictly in your journalistic style.

**Result displayed in index.html:**
**Title:**
Jordan’s First AI Triage Assistant Slashes ER Wait Times—But Misreads Elderly Cardiac Signs, Prompting a Nationwide Review

**Introduction:**
A mid‑sized hospital in Amman deployed an AI‑driven triage assistant that claimed to reduce emergency‑room waiting times by 40%, and the system did accelerate routine check‑ins during its inaugural month. However, nurses observed a pattern of misclassifying subtle cardiac symptoms in older patients, leading administrators to halt the rollout and scrutinize the model’s training data. The episode has ignited a broader debate across Jordan about the appropriate level of autonomy for AI tools in clinical settings before rigorous, real‑world auditing is mandated.

**What surprised me:**
Working through code turns a prompt into a repeatable output pipeline like `index.html`, making the persona feel like part of a real workflow rather than a one-off chat. It also forces tighter preparation up front because every call consumes quota and leaves no room for casual trial-and-error.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
`SYSTEM_PROMPT` defines the agent's identity, voice, and standing rules across calls, while `USER_PROMPT` provides the specific event and task to execute in this request.
---

## Full Article Prompt

**Breaking-news user prompt (`USER_PROMPT_SERIOUS`):**
Write a full breaking-news article about this event: A mid-sized hospital in Amman launched an AI triage assistant designed to cut emergency room waiting times by 40%. During its first month, the system sped up routine check-ins, but nurses noticed it consistently misclassified subtle cardiac symptoms in older patients. Hospital administrators paused the rollout to investigate the training data and retrain the model with local clinical records, sparking a national debate over clinical AI autonomy before real-world auditing. Include: (1) a punchy, specific title, (2) a 2-to-3-sentence introduction, (3) 3 to 4 short body paragraphs, and (4) a closing quote from someone involved (such as a charge nurse or hospital administrator), introduced naturally.

**Satirical user prompt (`USER_PROMPT_SATIRICAL`):**
Rewrite the exact same facts about the Amman hospital AI triage assistant as dry, deadpan satire for The Levant Ledger's satirical section. Keep every fact unchanged (the 40% wait-time target, faster routine check-ins in month one, misclassified subtle cardiac symptoms in older patients, the paused rollout, retraining on local clinical records, and the national auditing debate), but deliver the piece with understated bureaucratic irony rather than punchlines or exclamation marks. Include: (1) a dry, punchy title, (2) a 2-to-3-sentence introduction, (3) 3 to 4 short body paragraphs, and (4) a closing quote from someone involved, introduced naturally.

**What changed between the two prompts:**
The underlying facts and structural constraints stayed identical, while the framing shifted from urgent breaking-news reporting to understated, deadpan bureaucratic irony—explicitly instructing the model to avoid punchlines or exclamation marks.

**3 tips for a colleague generating journalistic content with AI:**
1. **Lock the facts before shifting the tone:** State exact numbers, entities, and boundaries up front so stylistic rewrites do not distort or drop details.
2. **Define tone with negative constraints:** Pairing a target voice (such as deadpan satire) with what to avoid (jokes, exclamation marks, hype) keeps the output grounded.
3. **Specify structural slots explicitly:** Requesting exact sentence counts, paragraph ranges, and a naturally introduced closing quote reduces post-edit rewrites.
