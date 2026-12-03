# StyleGenome

StyleGenome is an Agent Skill for applying the Intellectual Rogue 2.3 writing profile and turning source material into reusable writing instructions. It can draft, revise, extract an evidence-linked fingerprint, validate fingerprint JSON, or compile prompts from an existing fingerprint.

## Use in Codex

Ask Codex to install the skill with this prompt.

~~~text
Use $skill-installer to install skills/stylegenome from Rizkin/style_repo on GitHub.
~~~

Invoke `$stylegenome` and name the task. The [skill entry point](skills/stylegenome/SKILL.md) selects the relevant files.

~~~text
$stylegenome Draft this note in Intellectual Rogue 2.3. Keep the humour restrained.
$stylegenome Revise this draft for a recruiter. Preserve the facts and the call to action.
$stylegenome Extract a pilot fingerprint from these three transcripts.
$stylegenome Compile this fingerprint JSON into generation and editor prompts.
$stylegenome Check this fingerprint JSON against the v1.0 schema.
~~~

For another assistant, give it access to the entire [skill directory](skills/stylegenome) and ask it to start at `SKILL.md`. If the assistant accepts only pasted text, supply the entry point and the reference for the route you want.

## Validate a fingerprint locally

Install Python's JSON Schema validator and run the following from the repository root.

~~~sh
python -m pip install "jsonschema[format]>=4.18,<5"
python skills/stylegenome/scripts/validate_fingerprint.py path/to/fingerprint.json
~~~

The command checks v1.0 schema conformance and exits nonzero for invalid files. Evidence quality, semantic consistency and independent validation require separate review.

## Repository contents

| File | Purpose |
| --- | --- |
| [SKILL.md](skills/stylegenome/SKILL.md) | Task routing and instructions for assistants |
| [Intellectual Rogue 2.3](skills/stylegenome/references/intellectual-rogue-2.3.md) | Writing mechanisms, intensity, and editing guidance |
| [Extraction protocol](skills/stylegenome/references/extraction-v1.0.md) | How to build an evidence-linked fingerprint |
| [Fingerprint schema](skills/stylegenome/references/fingerprint-schema-v1.0.json) | The StyleGenome v1.0 JSON contract |
| [Compiler](skills/stylegenome/references/compiler-v1.0.md) | Templates for compilation, generation, and editorial review |
