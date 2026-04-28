<div align="center">

# 📓 信息资产 Skill (sk-info-assets)

把**飞书豆 / 飞书妙记**的录音转写,提炼成 8 节"信息资产"结构化笔记。

适用于会议、访谈、课程、播客、讲座——**任何值得沉淀的录音**。

[简介](#简介) · [适用场景](#适用场景) · [安装](#安装) · [使用](#使用) · [进阶](#进阶为讲者或场景做专属版) · [致谢](#致谢)

**作者:司徒K** · [www.situking.com](https://www.situking.com) · 由「司徒K的贾维斯」优化生成

</div>

---

## 简介

这是一个 [Claude Skill](https://docs.claude.com),专门处理飞书豆(AI 录音豆)/ 飞书妙记的录音转写文本。

它的核心理念:**不分析逐字稿,分析里面的信息资产**——

> 不关心"它讲了什么",关心"哪些信息值得留下来"。

工作流是 **录音 → 分析 → 沉淀 → 检索** 的完整闭环——不是一次性总结,而是把每一段录音都变成可复用的资产。

---

## 适用场景

| 场景 | 例子 |
|------|------|
| 🎯 **会议纪要** | 周会、复盘会、决策会、Brainstorm、客户拜访 |
| 🎙️ **访谈** | 用户访谈、专家访谈、播客录制、招聘面谈 |
| 📚 **课程 / 讲座** | 线下课、付费课、培训、分享会 |
| 🎧 **播客 / 演讲** | 长内容收听、TED 类演讲、行业大会 |
| 💬 **对话 / 1on1** | 重要对谈、咨询、辅导、Mentoring |

任何超过 5 分钟、有内容密度的录音,都值得喂给它。

---

## 它会产出什么(8 节结构)

| 节 | 内容 |
|----|------|
| 0 | **信息资产看板** — 1 屏数字概览 |
| 1 | **这个内容讲了什么** — 高保真复盘 + 概念释义 |
| 2 | **哪些对业务有启发** — 改产品 / 课 / 交付 / 私域 |
| 3 | **哪些能变成内容素材** — 朋友圈 / 公众号 / 视频 / 直播金句、案例 |
| 4 | **哪些能沉淀成方法和工具** — SOP、提示词、Skill、Agent |
| 5 | **哪些应该变成行动或问题** — 马上做、要讨论、问大佬、待存档 |
| 6 | **收束陈述** — 五连排比 + 整体判断 |
| 7 | **资产关系图** — Mermaid 可视化交叉引用 |

每条资产带 **稳定 ID + 三标签**:`[ID]` `[来源:讲者讲/我引申/他人问]` `[价值:高/中/低]` `[时间:HH:MM:SS]`,价值评级走严格的三步决策树——不允许凭感觉打分。

---

## 安装

### 方式 1:Claude.ai(图形界面,推荐普通用户)

1. 下载本仓库:点击右上角 **Code → Download ZIP**,或:
   ```bash
   git clone https://github.com/<your-username>/sk-info-assets.git
   ```

2. 进入仓库目录,运行打包脚本:
   ```bash
   cd sk-info-assets
   bash package.sh
   ```
   会生成 `sk-info-assets.skill` 文件。

3. 打开 [Claude.ai](https://claude.ai),进入 **Settings → Skills**(具体位置以官方界面为准),上传 `sk-info-assets.skill`。

4. 在新对话中粘一段录音转写文本,Claude 会自动激活本 Skill。

### 方式 2:Claude Code(命令行)

```bash
git clone https://github.com/<your-username>/sk-info-assets.git
mkdir -p ~/.claude/skills
cp -r sk-info-assets/sk-info-assets ~/.claude/skills/
```

之后在 Claude Code 会话中,贴入录音转写文本即会自动触发。

### 方式 3:Claude API(开发者)

把 `sk-info-assets/SKILL.md` 的 frontmatter `description` 字段加进你的 system prompt,把 `references/` 里的内容按需 inline 进上下文。详见 [Anthropic Skills 文档](https://docs.claude.com)。

---

## 使用

最简单的用法——开个新对话,把飞书豆 / 飞书妙记的录音转写文本粘进去:

```
[00:00:05] 张总:我们今天主要讨论 Q4 的目标设定 ……
[00:00:18] 李总:我觉得渠道这块还是要重点投入 ……
……(完整录音转写)

帮我整理这场会议的信息资产笔记。
```

或者:

```
(粘贴一段访谈 / 课程 / 播客的转写)

提炼信息资产
```

Claude 会自动完成:

1. **检测长度** — 长稿自动按时间戳分块
2. **抽取原料** — 给每条标三标签(来源 / 价值 / 时间)
3. **按 8 节模板成稿** — 含 ID 和交叉引用
4. **画资产关系图** — Mermaid 流程图,可视化引用网络

### 想要漂亮的卡片版?

成稿之后追问一句:

> 再给我一份 HTML 卡片版

会输出米色羊皮纸 + 砖红编号的视觉版本,适合发朋友圈、导出 PDF、嵌 Notion。

### 输入支持

- ✅ 粘贴的纯文本 / Markdown
- ✅ 上传 `.txt` / `.md` / `.docx` 文件
- ✅ 飞书豆 / 妙记分享链接(需登录态时会提示你导出后再粘贴)

---

## 进阶:为讲者或场景做专属版

如果你**长期跟某位讲者**(某位老师 / 嘉宾 / 同事)或**有重复发生的场景**(每周复盘会、用户访谈系列、季度对齐会),可以克隆出一个专属版本——触发更精准、风格更贴合。

详细步骤见 [`sk-info-assets/references/cloning_guide.md`](sk-info-assets/references/cloning_guide.md)。简要流程:

1. 复制 `sk-info-assets/` 为 `sk-info-assets-{slug}/`(例:`sk-info-assets-weekly-review/`)
2. 改 SKILL.md 的 `name` 和 `description`(塞入该讲者高频词或场景关键词)
3. 新增 `glossary.md` 写入常用术语
4. 加"风格指引"小节
5. 重新 `package.sh` 打包

⚠️ 但如果你只是偶尔整理一段录音,**通用版完全够用**——无需克隆。

---

## 文件结构

```
sk-info-assets-repo/
├── README.md                       ← 你正在看的这个
├── LICENSE                         ← MIT 许可
├── .gitignore
├── package.sh                      ← 一键打包成 .skill 文件
└── sk-info-assets/                 ← Skill 本体(发到 Claude 的就是这个目录)
    ├── SKILL.md                    ← 主入口,含 YAML 触发声明
    ├── scripts/
    │   └── chunk_transcript.py     ← 长度检测 + 智能分块
    ├── references/
    │   ├── output_templates.md     ← 8 节模板 + 决策树 + ID + 关系图
    │   ├── workflow.md             ← 工作流细节
    │   ├── rendering.md            ← HTML 渲染指南
    │   └── cloning_guide.md        ← 进阶克隆步骤
    └── assets/
        └── render_template.html    ← HTML 卡片渲染模板
```

---

## 致谢

- **五类信息资产框架**借鉴自何锦成的"我不分析逐字稿,我分析里面的信息资产"方法论
- 在其基础上扩展了:三标签元数据、价值评级决策树、稳定 ID + 交叉引用、资产关系图、HTML 卡片渲染
- 飞书豆 / 飞书妙记是字节跳动飞书旗下的 AI 录音转写产品,本 Skill 与之无官方关联

---

## 许可

[MIT License](LICENSE) © 2026 司徒K

允许商用、修改、分发,但**必须保留版权声明**(每个文件顶部的署名注释,以及 LICENSE 文件)。

---

## 更新日志

- **V3.0**(2026-04):五类信息资产框架,8 节输出,三标签 + 决策树 + 稳定 ID + 资产关系图 + HTML 渲染;场景从课程扩展到全部录音类型(会议 / 访谈 / 播客等)
- V2.0:升级为五类信息资产(借鉴何锦成框架)
- V1.0:四件套结构(大纲 / 卡片 / 金句 / 行动)

---

## 反馈与贡献

发现 bug、有改进建议、想分享你的 clone 版本?欢迎在本仓库提 Issue 或 Pull Request。

也可以来 [www.situking.com](https://www.situking.com) 和「司徒K的贾维斯」交流。
