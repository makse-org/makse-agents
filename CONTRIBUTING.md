# Contributing to MakSe AIter Egos

Help job seekers practice engineering with MakSe, Maia, Aiden, Daria, Maistre, Zakaria and TestDriven. One focused pull request gives learners a concrete change to discuss.

## What to contribute

| Prefix | Example |
| --- | --- |
| feat(challenge) | Add an empty-query debugging exercise |
| fix(prompt) | Clarify an educational instruction |
| feat(i18n) | Translate an English role or mission into French or Hebrew |
| docs(evidence) | Add a rubric with a fictional example |

## Browser edits

Open agents/AGENT/profile.json. Use the pencil icon, propose a change on a separate branch and explain how it helps learners. Complete the PR template. For Hebrew, review directionality alongside English identifiers.

## Local workflow

Fork the repository. Replace YOUR-USERNAME with your handle.

```bash
git clone https://github.com/YOUR-USERNAME/makse-agents.git
cd makse-agents
git switch -c feat/testdriven-edge-case-challenge
python3 -m pip install jsonschema==4.26.0
```

Edit the profile, then run the following commands.

```bash
python3 -m json.tool agents/testdriven/profile.json
python3 validate.py
git add agents/testdriven/profile.json
git diff --staged
git commit -m "feat(challenge): add empty-query edge case for TestDriven"
git push -u origin feat/testdriven-edge-case-challenge
```

Open a pull request to main. Include the expected outcome, actual result and evidence. A maintainer reviews the diff and CI results before merging.

## Safety and governance

Use fictional examples. No personal data, client details, API keys, tokens or private repository URLs. No prompt injections, live execution or instructions outside the educational role. Profiles are content only. Require a human reviewer and passing checks. Maintainers must not auto-merge community changes. Be specific, constructive and respectful.

## License

Contributions to this component are licensed under GNU GPL version 3. See LICENSE.

## Checks before review
Install both hooks as described in the [README](README.md). All seven profiles require English role and mission text and the safety boundaries. Translations are welcome. Submit both role and mission for each language. A prompts.md file must start with a single H1 title followed by a nonempty instruction. Use only fictional examples. Keep contributions in UTF-8 text. Check names, privacy, factual accuracy and teaching quality manually. The independent Git Foundations sandbox retains its own MIT license.
