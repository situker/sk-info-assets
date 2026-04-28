<!-- ─────────────────────────────────────────────
 作者:司徒K  |  版本:V3.0  |  www.situking.com
 本提示词由「司徒K的贾维斯」优化生成,转载请保留署名
───────────────────────────────────────────── -->

# HTML 渲染指南

把成稿(Markdown 五类资产)渲染成视觉化版本——米色羊皮纸底、衬线字体、砖红编号——适合发朋友圈、社群、Notion 嵌入、PDF 导出。

视觉风格借鉴自何锦成"信息资产"卡片体系。

---

## 何时启用渲染

- ✅ 用户明确说"做成卡片版"、"发朋友圈用的版本"、"导出 PDF"、"做成图片"
- ✅ 用户说"按何锦成那种风格"、"漂亮一点"、"美化"
- ❌ 默认不启用——Markdown 输出才是主输出,HTML 是按需追加

---

## 渲染流程

### Step 1 — 先完成 Markdown 成稿

按 `output_templates.md` 产出完整的 0-7(或 0-8)节 Markdown。HTML 渲染是**基于** Markdown 成稿,不是替代。

### Step 2 — 加载模板并填空

读 `assets/render_template.html`,模板里有 11 个占位符,逐一替换:

| 占位符 | 内容 | 来源 |
|--------|------|------|
| `{{CONTENT_TITLE}}` | 内容标题 | 信息资产看板的"内容定位" |
| `{{SPEAKER_NAME}}` | 讲者姓名 | 内容定位 |
| `{{N2}}` `{{N3}}` `{{N4}}` `{{N5}}` | 各资产类别条目数 | 看板表格 |
| `{{H2}}` `{{H3}}` `{{H4}}` `{{H5}}` | 各类别高价值条目数 | 看板表格 |
| `{{TOP2}}` `{{TOP3}}` `{{TOP4}}` `{{TOP5}}` | 各类别推荐优先看 | 看板表格 |
| `{{ONE_THING}}` | 今天最该记住的 1 件事 | 看板末尾 |
| `{{ASSET_1_HTML}}` ~ `{{ASSET_5_HTML}}` | 5 类资产正文(转 HTML) | Markdown 章节 1-5 |
| `{{VERDICT}}` | 收束陈述最后一句整体判断 | 第 6 节末句 |

### Step 3 — Markdown → HTML 片段约定

把每个 Asset 章节的 Markdown 转成下列 HTML 结构:

**单条资产条目**(用于 Asset 2/3/4/5 的具体条目):

```html
<div class="item">
    <span class="item-id">A2-1</span>
    <span class="item-title">把 system prompt 当产品迭代</span>
    <p>课上原意:司徒K反复强调 prompt 不是一次写完美 ……</p>
    <p>可迁移到我的场景:我们公众号的写作助手 prompt 三个月没动过 ……</p>
    <p>下一步:本周内给 3 个核心 prompt 加上版本号 + 变更记录</p>
    <div class="meta">
        <span class="tag">来源:我引申</span>
        <span class="tag value-high">价值:高</span>
        <span class="tag">时间:01:12:08</span>
    </div>
    <span class="xref">← 出自 A1-C3 三层结构 → 配合 A4-1 三层结构检查表</span>
</div>
```

**金句**(Asset 3 的金句子分类):

```html
<blockquote class="quote">
    "提示词工程不是写咒语,是在帮 AI 建立工作上下文。"
    <div class="meta" style="margin-top:10px;">
        <span class="item-id">A3-Q1</span>
        <span class="tag">来源:讲者讲</span>
        <span class="tag value-high">价值:高</span>
        <span class="tag">时间:00:08:22</span>
    </div>
</blockquote>
```

**Asset 1 的概念释义**(用 ul.clean):

```html
<ul class="clean">
    <li><strong>A1-C1 贾维斯化</strong>:把通用 AI 调教成贴合你个人工作模式的"贴身助理"。<span class="tag">00:32:14</span></li>
    <li><strong>A1-C2 均值输出</strong>:AI 在缺上下文时给出的"谁问都一样"的中庸结果。<span class="tag">00:24:55</span></li>
</ul>
```

### Step 4 — 价值标签的 CSS class

| 价值 | class |
|------|-------|
| 高 | `tag value-high` |
| 中 | `tag value-mid` |
| 低 | `tag value-low` |

### Step 5 — 输出文件

把填好的 HTML 保存到 `/mnt/user-data/outputs/{slug}_card.html`,然后用 `present_files` 交付给用户。

用户可以:
- 在浏览器打开,直接读
- 打印为 PDF(模板已含 `@media print` 样式)
- 截图发朋友圈
- 嵌入 Notion(粘贴 HTML 块)

---

## 字体说明

模板优先使用以下字体,按系统可用情况降级:

- 中文衬线:Noto Serif SC → Source Han Serif SC → Songti SC → STSong → 系统默认衬线
- 英文衬线:Playfair Display(用于"The Dashboard / The Five Assets" 标题)→ Georgia → 系统默认衬线

如果用户系统缺少这些字体,会回退到默认衬线——不影响整体气质。

---

## 风格变体(可选)

模板顶部的 `:root` CSS 变量集中控制所有颜色,需要时改变量即可衍生主题:

| 变量 | 默认 | 含义 |
|------|------|------|
| `--bg` | `#F4ECDC` | 外层背景 |
| `--bg-card` | `#FAF3E3` | 卡片底色 |
| `--accent` | `#B53A24` | 砖红主色(编号、强调) |
| `--accent-soft` | `#E8B4A6` | 浅红高亮 |
| `--rule` | `#C9BBA0` | 分隔线 |

例:深色主题改 `--bg: #1F1B16`、`--bg-card: #2A2520`、`--text: #E8DDC8`,其余不变,即得"深夜读书"版。

---

## 反模式

- ❌ 不要把 HTML 当主输出——Markdown 是源,HTML 是渲染
- ❌ 不要在 HTML 里加 mermaid 图(模板未集成 mermaid 引擎)。资产关系图保留在 Markdown 版本里
- ❌ 不要因为 HTML 美观就省略三标签——所有元数据必须保留
- ❌ 不要嵌入大量 JavaScript——保持纯 HTML+CSS,在 Notion / 邮件 / 微信公众号里也能保持样式
