# Skills

中文 | [English](README.en.md)

我的个人 Agent Skills，采用 MIT 许可。

## Skills

- [explain](skills/explain/SKILL.md)：用自然中文解释概念、代码职责、执行过程、架构和行为。
- [writing-docs](skills/writing-docs/SKILL.md)：编写和修订技术文档、README、RFC、PR 描述，整理结构并去掉套话。
- [unslop](skills/unslop/SKILL.md)：去掉文字中的 AI 表达痕迹，保留原意和预期语气。
- [requesting-code-review](skills/requesting-code-review/SKILL.md) 整理代码评审的范围和需求，并用中文模板请求评审。
- [receiving-code-review](skills/receiving-code-review/SKILL.md) 核实代码评审意见，逐项处理和验证。
- [verification-before-completion](skills/verification-before-completion/SKILL.md) 对照任务要求验证当前改动，根据结果报告完成情况。
- [finishing-a-development-branch](skills/finishing-a-development-branch/SKILL.md) 验证开发分支，完成本地合并、创建拉取请求或保留现状。

`explain` 和 `writing-docs` 使用 `unslop` 技能，请一并安装。

## 安装

安装前需要 Node.js 22.20 或更高版本。使用 [Vercel Skills CLI](https://github.com/vercel-labs/skills) 安装本仓库的技能：

```bash
npx skills add zhangyee/skills -g --skill explain writing-docs unslop requesting-code-review receiving-code-review verification-before-completion finishing-a-development-branch
```

按提示选择要安装到的 agent。`-g` 表示安装到用户目录，供不同项目使用；去掉 `-g` 则安装到当前项目。

只安装 `explain` 或 `writing-docs` 时，也需要同时安装 `unslop`，例如：

```bash
npx skills add zhangyee/skills -g --skill writing-docs unslop
```

可以追加 `-a codex` 等参数指定 agent，也可以先列出仓库中的技能：

```bash
npx skills add zhangyee/skills --list
```

## 本地开发

在仓库根目录运行 `scripts/list-skills.sh` 查看技能。运行 `scripts/link-skills.sh` 会把全部技能链接到 `~/.agents/skills`。例如，`~/.agents/skills/explain` 指向本仓库的 `skills/explain/`。只要仓库路径不变，修改源码后就无需重新安装。

用 `install` 安装，用 `remove` 卸载。可以指定一个或多个技能名。省略技能名等同于 `--all`，两个命令都会处理本仓库的全部技能。

| 目标 | 安装 | 卸载 |
| --- | --- | --- |
| 全局，全部技能 | `scripts/link-skills.sh` | `scripts/link-skills.sh remove --global --all` |
| 全局，指定技能 | `scripts/link-skills.sh install -g explain unslop` | `scripts/link-skills.sh remove -g explain unslop` |
| 当前项目，全部技能 | `scripts/link-skills.sh install -p . --all` | `scripts/link-skills.sh remove -p . --all` |
| 指定项目，指定技能 | `scripts/link-skills.sh install -p ../my-app explain unslop` | `scripts/link-skills.sh remove -p ../my-app explain unslop` |

`-g` 是 `--global` 的简写。`-p DIR` 或 `--project DIR` 使用已有项目的 `DIR/.agents/skills`。相对路径以运行命令时的工作目录为准。在其他项目中运行时，使用脚本的完整路径，例如 `~/src/skills/scripts/link-skills.sh install -p . explain unslop`。

安装会跳过已有的正确链接。卸载只删除指向本仓库对应技能的符号链接，跳过未安装的技能。遇到同名文件、目录或指向其他位置的链接时，脚本保留原项，报告冲突，处理其余技能后以非零状态退出。

新增技能时，在 `skills/<name>/` 下创建 `SKILL.md`，按需加入 `scripts/`、`references/` 或 `assets/`，然后重新运行安装命令。在独立的 agent 会话中测试实际任务。

## 比较 skill 版本

平时直接编辑并用 Git 记录。需要验证某次改动时，选择旧提交与当前源码运行相同任务：

```bash
python3 scripts/eval-skills.py compare --skill writing-docs --baseline HEAD --model gpt-6.1-sol
```

这里 `HEAD` 指最近一次提交，默认候选版本为当前 `skills/` 源码，包括尚未提交的修改；也可以把 `--baseline` 换成提交 SHA、tag 或分支。无需在编辑前运行脚本或手动创建快照。

工具会自行取出两组源码及依赖，在独立会话中执行任务并生成 A / B 对照页。任务、版本、输出和评分保存在本次 `.eval-runs/` 运行记录中，默认不提交到 Git。评测使用 Codex CLI 配额，由你显式运行。重复运行、模型评分、人工反馈及失败恢复见 [评测说明](evals/README.md)。

## 许可与来源

本项目采用 [MIT 许可](LICENSE)。根目录 LICENSE 保留 Yee Zhang 和 Matt Pocock 的版权声明及共同的 MIT 许可正文。

`scripts/link-skills.sh` 和 `scripts/list-skills.sh` 来自 [Matt Pocock 的 skills 仓库](https://github.com/mattpocock/skills/tree/8666e05d641f6922993616e92c0cf54a85080bd7/scripts)。本仓库修改了链接脚本，列举脚本保留上游行为。Matt Pocock 的版权及 MIT 许可保存在根目录 LICENSE。

`explain`、`writing-docs` 和 `unslop` 包含改编自 Lauren Tan（poteto）的 [pstack skills](https://github.com/cursor/plugins/tree/2776ddd2355d6d6c8747d3964600f28daf62f049/pstack) 的内容。具体来源、改编说明及 Lauren Tan 的版权和 MIT 许可分别保存在 [explain 来源声明](skills/explain/NOTICE)、[writing-docs 来源声明](skills/writing-docs/NOTICE)和 [unslop 来源声明](skills/unslop/NOTICE)中，随各 skill 一起分发。

新增的评审、验证和分支收尾技能包含改编自 Jesse Vincent 的内容。版权声明和 MIT 许可随各技能分发。[请求评审](skills/requesting-code-review/LICENSE) · [处理评审](skills/receiving-code-review/LICENSE) · [完成前验证](skills/verification-before-completion/LICENSE) · [分支收尾](skills/finishing-a-development-branch/LICENSE)
