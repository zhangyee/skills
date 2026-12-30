# Skills

[中文](README.md) | English

My personal Agent Skills, released under the MIT license.

## Skills

- [explain](skills/explain/SKILL.md): Explain concepts, code responsibilities, execution flows, architecture, and behavior in natural Chinese.
- [writing-docs](skills/writing-docs/SKILL.md): Write and revise technical documentation, READMEs, RFCs, and PR descriptions. Organize the content and remove filler.
- [unslop](skills/unslop/SKILL.md): Remove AI writing patterns while preserving the meaning and intended tone.
- [requesting-code-review](skills/requesting-code-review/SKILL.md) Prepare the scope and requirements for a code review using a Chinese template.
- [receiving-code-review](skills/receiving-code-review/SKILL.md) Verify, address, and test code review feedback. Written in Chinese.
- [verification-before-completion](skills/verification-before-completion/SKILL.md) Verify the current changes against the task requirements before reporting completion. Written in Chinese.
- [finishing-a-development-branch](skills/finishing-a-development-branch/SKILL.md) Verify a development branch, then merge it locally, open a pull request, or keep it as is. Written in Chinese.

`explain` and `writing-docs` use `unslop`. Install them together.

## Install

Requires Node.js 22.20 or later. Install the skills with the [Vercel Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add zhangyee/skills -g --skill explain writing-docs unslop requesting-code-review receiving-code-review verification-before-completion finishing-a-development-branch
```

Follow the prompts to choose the agents to install to. The `-g` flag installs to your user directory for use across projects. Omit `-g` to install to the current project.

If you install only `explain` or `writing-docs`, also install `unslop`. For example:

```bash
npx skills add zhangyee/skills -g --skill writing-docs unslop
```

Add a flag such as `-a codex` to choose an agent. To list the skills in this repository before installing:

```bash
npx skills add zhangyee/skills --list
```

## Local development

Run `scripts/list-skills.sh` from the repository root to list the skills. Run `scripts/link-skills.sh` to link all skills to `~/.agents/skills`. For example, `~/.agents/skills/explain` points to `skills/explain/` in this repository. Keep the checkout at the same path. Source changes take effect without reinstalling.

Use `install` to create links and `remove` to remove them. Give one or more skill names, or use `--all` for every skill in this checkout. Omitting the names also selects all skills.

| Destination and skills | Install | Remove |
| --- | --- | --- |
| Global, all skills | `scripts/link-skills.sh` | `scripts/link-skills.sh remove --global --all` |
| Global, selected skills | `scripts/link-skills.sh install -g explain unslop` | `scripts/link-skills.sh remove -g explain unslop` |
| Current project, all skills | `scripts/link-skills.sh install -p . --all` | `scripts/link-skills.sh remove -p . --all` |
| Specific project, selected skills | `scripts/link-skills.sh install -p ../my-app explain unslop` | `scripts/link-skills.sh remove -p ../my-app explain unslop` |

`-g` is short for `--global`. Use `-p DIR` or `--project DIR` to manage links in `DIR/.agents/skills` for an existing project. Relative paths start at your current working directory. From another project, use the full script path, for example `~/src/skills/scripts/link-skills.sh install -p . explain unslop`.

`install` skips correct links. `remove` deletes only symlinks to the corresponding skills in this checkout and skips missing links. Both commands preserve files, directories, and other links with matching names. The script reports conflicts, processes the remaining skills, and exits with a nonzero status if any conflicts occurred.

To add a skill, create `SKILL.md` under `skills/<name>/`. Add `scripts/`, `references/`, or `assets/` as needed, then rerun the install command. Test real tasks in a separate agent session.

## Compare skill versions

Edit the skills and record versions with Git. When you need to evaluate a change, run the same tasks against an earlier commit and your current source:

```bash
python3 scripts/eval-skills.py compare --skill writing-docs --baseline HEAD --model gpt-6.1-sol
```

`HEAD` is the latest commit. By default, the candidate is the current `skills/` source, including uncommitted changes. You can also set `--baseline` to a commit SHA, tag, or branch. You do not need to run a script before editing or create snapshots manually.

The tool retrieves both versions and their dependencies, runs tasks in separate sessions, and generates a page for comparing the two sets of outputs. It saves the tasks, versions, outputs, and grades in the run's `.eval-runs/` directory, which Git ignores by default. Evaluations use your Codex CLI quota and run only when you start them. See the [evaluation guide (Chinese)](evals/README.md) for repeated runs, model grading, human feedback, and recovery after failures.

## License and sources

This project uses the [MIT license](LICENSE). The root LICENSE contains the copyright notices for Yee Zhang and Matt Pocock, followed by the shared MIT license text.

`scripts/link-skills.sh` and `scripts/list-skills.sh` come from [Matt Pocock's skills repository](https://github.com/mattpocock/skills/tree/8666e05d641f6922993616e92c0cf54a85080bd7/scripts). This repository adapts the linking script and retains the upstream listing script. Matt Pocock's copyright notice and MIT license are included in the root LICENSE.

`explain`, `writing-docs`, and `unslop` contain material adapted from Lauren Tan's (poteto) [pstack skills](https://github.com/cursor/plugins/tree/2776ddd2355d6d6c8747d3964600f28daf62f049/pstack). The sources, adaptation notes, and Lauren Tan's copyright notice and MIT license are preserved in the [explain notice](skills/explain/NOTICE), [writing-docs notice](skills/writing-docs/NOTICE), and [unslop notice](skills/unslop/NOTICE). Each notice is distributed with its skill.

The code review, verification, and branch completion skills contain material adapted from Jesse Vincent. Each skill includes the copyright notice and MIT license. [Requesting review](skills/requesting-code-review/LICENSE) · [Receiving review](skills/receiving-code-review/LICENSE) · [Verifying completion](skills/verification-before-completion/LICENSE) · [Finishing a branch](skills/finishing-a-development-branch/LICENSE)
