<!-- ─────────────────────────────────────────────
 作者:司徒K  |  版本:V3.0  |  www.situking.com
 本提示词由「司徒K的贾维斯」优化生成,转载请保留署名
───────────────────────────────────────────── -->

# 进阶:为讲者或场景做专属克隆版(可选)

> **本指南是"进阶可选"路径,不是必读。**
> `sk-info-assets` 通用版可直接处理任何录音内容——只有当你需要**触发更精准、风格更贴合**时,才考虑克隆。

本指南教你(或 Claude)把 `sk-info-assets` 复制为专属 Skill。两种典型路径:

- **路径 A — 讲者专属**:为某位高频讲者(老师 / 嘉宾 / 同事)做的版本。例:`sk-info-assets-situk`(司徒K老师专属)
- **路径 B — 场景专属**:为某类重复发生的场景做的版本。例:`sk-info-assets-weekly-review`(每周复盘会专用)、`sk-info-assets-user-interview`(用户访谈系列)、`sk-info-assets-podcast`(播客整理)

两条路径的克隆流程一样,差别只在 description 里塞什么关键词、glossary 里写什么术语。

---

## 为什么要克隆?(什么时候才值得做)

✅ **值得克隆**:
- 你长期跟某位讲者(>5 次录音),想让 Claude 看到该讲者关键词就自动用更贴合的风格
- 你有固定发生的场景(每周复盘、用户访谈系列),想让团队的笔记规范统一稳定
- 你想稳定保存某讲者/某场景专属的 glossary 和风格指引
- 团队需要分发可复用的笔记模板

❌ **不值得克隆**:
- 偶尔整理一段录音——通用版加个临时 glossary.md 就够
- 风格和通用版默认风格差异很小
- 一次性整理,不会复发的场景

---

## 5 步克隆(以司徒K老师为例)

### Step 1 — 复制目录

```bash
cp -r sk-info-assets sk-info-assets-situk
cd sk-info-assets-situk
```

命名规范:`sk-info-assets-{teacher-slug}`,slug 是讲者名的小写无空格拼音/简写。例:
- 司徒K老师 → `sk-info-assets-situk`
- 李笑来讲者 → `sk-info-assets-li-xiao-lai`
- Andrew Ng → `sk-info-assets-andrew-ng`

### Step 2 — 改 SKILL.md 的 frontmatter

打开 `SKILL.md`,把 frontmatter 整段替换为下面这种结构。**关键是 description 里塞入该讲者的高频词**,用以提升触发精度。

司徒K老师的版本(作为范本):

```yaml
---
name: sk-info-assets-situk
description: Use this skill when the user provides a 飞书妙记/飞书豆 transcript of 司徒K老师's course or lecture (situking.com / 司徒K的贾维斯) and wants 信息资产 notes. Triggers include any pasted transcript mentioning 司徒K, 贾维斯, Jarvis, 提示词工程, AI 工作流, 个人语料库, 三层结构, 贾维斯化, situking; uploaded .txt/.md/.docx files containing these terms with timestamp markers; feishu.cn/minutes links shared in the context of 司徒K's class; or explicit requests like "整理司徒K老师的课", "把司徒K这节课转成笔记", "提炼司徒K的课程精要". Produces 8-section notes following the five-information-asset framework with stable IDs, three-tag metadata, value rating decision tree, cross-references, and asset relationship diagram - in 司徒K's signature direct + playful tone. Auto-chunks long transcripts. Do NOT use for: courses by other teachers (use their dedicated skill or sk-info-assets), generic Miaoji transcripts without 司徒K-related terms (use sk-info-assets instead), or non-course transcripts.
---
```

要点:
- `name` 与目录名必须一致
- description 里**前 200 字符**塞最具识别度的词(讲者名 + 2-3 个高频概念)
- description 末尾用 "Do NOT use for ..." 划清边界,防止过度触发

### Step 3 — 改 SKILL.md 的正文

主要改两处:

**3.1 把"克隆为特定讲者 Skill"那一节整段删掉**

克隆出来的 Skill 不再需要"如何克隆"的元说明。

**3.2 在 SKILL.md 末尾增加"风格指引"小节**

```markdown
## 风格指引(司徒K老师)

司徒K老师讲课特征:
- 直接、不绕弯,常用 "本质上其实就是……" "说白了……" 这类断言句
- 喜欢用三段式排比("不是 X,不是 Y,而是 Z")
- 爱举自己的真实案例(尤其 AI 工具调教经历)
- 常用术语见 glossary.md

成稿要求(按 5 类资产):
- **资产 #3 内容素材**(金句、观点、案例)— 贴近司徒K的口语+排比调性,但不硬塞段子
- **资产 #1 高保真复盘** 与 **#4 方法工具** — 中性书面语,不要风格化
- **资产 #2 业务启发** 与 **#5 行动问题** — 简洁直陈,司徒K本人风格中"直接"这一面对应
- **收束陈述** — 借用何锦成五连排比体例,最后一句的整体判断要"司徒K味"
- 引用案例时如果是司徒K老师的亲身经历,在标题里标注 "(司徒K案例)"
```

### Step 4 — 创建 glossary.md

在 Skill 根目录(和 SKILL.md 同级)新建 `glossary.md`。司徒K老师版本起手范本:

```markdown
# 司徒K老师常用术语

> 抽取阶段遇到下列词,优先采用此处定义,而不是当场即兴解释。
> 此文件持续维护——每次整理新课程后,把新出现且高频的词补到这里。

## 贾维斯(Jarvis)
司徒K老师对个人 AI 助手的统称,特指经过精心调教、能贴身工作的 Claude/GPT 实例。命名取自钢铁侠的 AI 管家。

## 贾维斯化(Jarvisization)
把通用 AI 调教成贴合你个人工作模式的"贴身助理"的过程。核心三件事:喂语料、定人格、迭代 prompt。

## 个人语料库
你过去产出的所有文字内容(文章、笔记、聊天记录、邮件)的集合。是贾维斯化的原料。

## 提示词的三层结构
角色层 + 任务层 + 输出层。司徒K老师认为三者权重相当,缺一不可。

## 均值文章 / 均值输出
AI 在没有上下文时给出的"谁问都一样"的中庸结果。司徒K老师视之为提示词不到位的标志。

## 迭代法 prompt
不一次性写完美 prompt,而是先粗糙开跑,看输出再修正,通常 3-5 轮收敛。

<!-- 后续补充新术语在这里 -->
```

> 起初只需 5-10 条核心术语。整理过 2-3 次该讲者的课程后,glossary 自然会丰满起来。

### Step 5 — 自检并测试

打开 `SKILL.md` 自检:
- [ ] frontmatter 的 `name` 与目录名一致
- [ ] description 长度 < 1024 字符
- [ ] description 含讲者名 + 2-3 个高频词
- [ ] description 末尾有 "Do NOT use for ..." 边界声明
- [ ] 正文已删除"克隆为特定讲者 Skill"那一节
- [ ] 正文末尾已加"风格指引"
- [ ] `glossary.md` 已创建,至少 5 条术语
- [ ] `scripts/chunk_transcript.py` 仍在原位(未被误删)
- [ ] `references/output_templates.md` 仍在原位

测试触发:开个新会话,粘一段司徒K老师的转录稿(或写"帮我整理司徒K老师上周那节关于贾维斯的课"),看是否激活到 `sk-info-assets-situk` 而非通用版 `sk-info-assets`。

---

## 多讲者并存时的触发优先级

当用户的 Anthropic 账号同时安装了通用版 `sk-info-assets`、`sk-info-assets-situk`、`sk-info-assets-li-xiao-lai` 时,触发器的判断逻辑(简化):

1. 转录稿/请求中含某讲者专属高频词 → 该讲者专属 Skill 优先
2. 仅有飞书妙记/飞书豆特征,无任何讲者线索 → 模板兜底
3. 用户在请求中明确说出讲者名 → 直接锁定该讲者专属 Skill

为了让(1)稳定生效,**不同讲者的 description 之间要避免高频词重叠**。如果两位讲者都讲"提示词工程",就在司徒K的 description 里突出"贾维斯",在另一位的 description 里突出该位讲者的独门概念,以此区分。

---

## 维护节奏

| 时机 | 动作 |
|------|------|
| 整理过 3 节课后 | 回看 glossary,补漏、合并、淘汰 |
| 抽取阶段反复打错讲者风格 | 调整 SKILL.md 的"风格指引" |
| 多次未触发(用户每次都要手动指定) | 检查 description 的高频词是否选错;用真实问句重测 |
| 多次错触发(其他讲者的课也激活了这个 Skill) | 在 description 末尾加更具体的 "Do NOT use for ..." |

---

## 反模式(不要做)

- ❌ **不要**把模板原地改成某讲者的版本——失去模板,以后造其他讲者的就没起点了
- ❌ **不要**让多个讲者 Skill 共用一个 glossary——术语混合会导致定义冲突
- ❌ **不要**在 description 里堆砌过多关键词("xxx,yyy,zzz,aaa,bbb,ccc...")——超过 5-6 个就稀释信号,反而降低触发精度
- ❌ **不要**省略 glossary——这是克隆的核心增量,没有 glossary 的克隆 = 模板 + 改名,价值不大
