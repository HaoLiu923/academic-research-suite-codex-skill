# Academic Research Suite Codex Skill

Codex-native wrapper for Cheng-I Wu's Academic Research Skills (ARS), adapted from:

https://github.com/Imbad0202/academic-research-skills

This repository contains the Codex skill entrypoint, mode map, and helper scripts. The upstream ARS source is fetched into `references/source` at install time.

## Install

```bash
git clone https://github.com/<your-user>/academic-research-suite-codex-skill.git
cd academic-research-suite-codex-skill
scripts/bootstrap-source.sh
mkdir -p ~/.codex/skills
ln -s "$PWD" ~/.codex/skills/academic-research-suite
```

Then invoke it in Codex with:

```text
Use $academic-research-suite to plan a literature review on ...
```

ARS-style aliases such as `ars-plan`, `ars-lit-review`, `ars-reviewer`, and `ars-full` are documented in `references/mode-map.md`.

## Verify

```bash
python3 /Users/Admin/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
scripts/ars-status.py
```

## License

This wrapper is published under the same non-commercial license terms as the upstream ARS project. See `LICENSE` and `NOTICE.md`.
