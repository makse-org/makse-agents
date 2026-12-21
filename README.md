# MakSe AIter Egos
[Start the 10 Git Missions](git-foundations/README.md) · [Improve an AIter Ego (Submit a PR)](CONTRIBUTING.md)

Practice on a personal sandbox, then contribute to a shared project. Use only the contents of git-foundations for your sandbox. Keep the hidden .github directory. The standalone sandbox is MIT licensed. Agent materials are GPL v3.

## Meet the seven guides
[MakSe](agents/makse/profile.json) helps set a goal. [Maia](agents/maia/profile.json) organizes work. [Zakaria](agents/zakaria/profile.json) guides design. [Aiden](agents/aiden/profile.json) checks costs. [Daria](agents/daria/profile.json) helps present the result. [TestDriven](agents/testdriven/profile.json) checks evidence. [Maistre](agents/maistre/profile.json) connects decisions to learning.

These profiles describe educational roles. They do not execute instructions. Use English as a fallback and check Hebrew right-to-left layout. See the [schema](schemas/agent-profile.schema.json).

## Checks
Run Python 3.12 and Git from the repository root.

```sh
python -m pip install jsonschema==4.26.0 pre-commit
pre-commit install --hook-type pre-commit --hook-type pre-push
pre-commit run --all-files
python validate.py
python -m unittest discover -s tests -v
python test_sandbox.py
```

The validate job runs on every PR to main, including web edits. It checks tracked UTF-8 files for common credential and email patterns. A local Git integration test simulates profile and PR data. Review meaning, privacy and examples manually. Do not paste secrets even in a failing PR.

## Next step
Read the [skills passport project brief](https://github.com/makse-org/portfolio-builder/issues/1). Ask for a small task before coding. Use a separate branch, test your change and explain the evidence in the PR.
