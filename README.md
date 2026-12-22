# FDE Workflow | AI 产品经理与前线交付

中文 Agent Skill，面向 AI 产品经理和 Forward Deployed Engineer。从真实业务问题出发，用证据验证价值，再推进方案、交互原型、工程实现、联调和现场交付。

## 安装主技能

```sh
git clone https://github.com/Shanna233/fde-workflow.git ~/.agents/skills/fde-workflow
python3 ~/.agents/skills/fde-workflow/check_dependencies.py
```

适用支持 Agent Skills 的工具；其他工具请按自己的全局技能位置安装。目录已存在时先比较，不覆盖。重新打开会话后使用 `$fde-workflow`。检测脚本只读本地文件，不会安装、联网、创建工单或读取项目数据。

## 依赖与安装

本项目是工作流编排 Skill，而非第三方技能的副本。每个专项能力从原作者仓库单独安装，使用前检查当前版本和许可；上游名称变更时按最新 README 修正。缺失时可直接采用主技能方法及 FALLBACK.md，不阻塞交付。PMPRD 不公开，仅列依赖及替代方法。

### 发现与计划

- 技能：`brainstorming`、`writing-plans`、`test-driven-development`、`systematic-debugging`、`verification-before-completion`
- 原仓库：https://github.com/obra/superpowers
- 安装：按仓库 README 为当前 AI 工具安装 Superpowers 插件；若只安装独立技能，先按上游文档检查互相依赖。

### 发现、领域、评审、现场

- 技能：`grill-me`、`domain-modeling`、`to-questionnaire`、`wayfinder`、`research`、`prototype`、`grill-with-docs`、`to-spec`、`to-tickets`、`implement`、`code-review`、`wizard`、`triage`、`retro`、`handoff`、`teach`、`wait-what`
- 原仓库：https://github.com/mattpocock/skills
- 安装：npx skills@latest add mattpocock/skills --skill=<技能名>  （逐项选择；按上游 setup-matt-pocock-skills 配置本地文件型 tracker，禁止自动建外部工单。）

### 产品视觉

- 技能：`interface-design`
- 原仓库：https://github.com/Dammyjay93/interface-design
- 安装：npx skills@latest add Dammyjay93/interface-design --skill=interface-design

### 营销视觉

- 技能：`design-taste-frontend`
- 原仓库：https://github.com/Leonxlnx/taste-skill
- 安装：npx skills@latest add Leonxlnx/taste-skill --skill=design-taste-frontend

### 交互细节

- 技能：`emil-design-eng`
- 原仓库：https://github.com/emilkowalski/skills
- 安装：npx skills@latest add emilkowalski/skills --skill=emil-design-eng

### 视觉精修

- 技能：`impeccable`
- 原仓库：https://github.com/pbakaus/impeccable
- 安装：按上游 README 为所用 Agent 安装 Impeccable（版本和入口随上游变动）。

### 可访问性

- 技能：`web-design-guidelines`
- 原仓库：https://github.com/vercel-labs/agent-skills
- 安装：npx skills@latest add vercel-labs/agent-skills --skill=web-design-guidelines

### 公开趋势研究

- 技能：`last30days-cn`
- 原仓库：https://github.com/Jesseovo/last30days-skill-cn
- 安装：遵循上游 README 的安装及数据源配置；明确授权范围，不默认开启任何需要登录的来源。

### 真实产品原型与 PRD

- 技能：`frontend-prototype-prd`
- 原仓库：未公开（私有）
- 安装：私有能力，不随仓库分发。已有合法安装可使用；否则执行 FALLBACK.md 的独立原型与评审方案。

完整逐技能清单见 [dependencies.json](dependencies.json)。使用 `python3 check_dependencies.py --root /path/to/skills` 添加其他目录；未找到磁盘文件不代表运行时插件一定缺失，应在 AI 工具的技能列表再确认。安装命令并未在全新环境中逐一执行，先查阅原作者说明。

## 用法

- `$fde-workflow` 从客户的一个需求开始，选最小业务切片，提供现状证据、可复跑测试、一个我能亲手做的检查。
- `$fde-workflow` 现有产品改版，从真实上线基线而不是旧 Demo 开始。
- `$fde-workflow` 需求已明确，从工程与验收阶段进入，区分模拟验证、真实联调和现网验证。

## 交付产物

- [SKILL.md](SKILL.md)：阶段选择与工作流
- [FALLBACK.md](FALLBACK.md)：不依赖 PMPRD 的实操路径、可复跑场景及交付模板
- [dependencies.json](dependencies.json)：29 项专项能力清单
- [check_dependencies.py](check_dependencies.py)：本地依赖检查
- `agents/openai.yaml`：Codex 展示元数据

默认不自动安装子技能、不自动建工单、不提交或推送业务代码、不上传客户资料、不连接生产后端。状态与数据以真实证据为准。第三方技能各自遵循原作者许可。本仓库不包含 PMPRD 源文件、公司资料或第三方技能代码。
