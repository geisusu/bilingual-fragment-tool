# bilingual-fragment-tool · 双语片段卡小工具

把公版名著的英文片段变成一张双语阅读卡：**英文原文 + 中文译文 + 片段里四级词的音标释义标注**。读名著顺带记单词，一张卡控制在一屏内。

## 用法

```bash
python3 bilingual_fragment.py \
  --en samples/pride_en.txt --zh samples/pride_zh.txt \
  --source "Pride and Prejudice · Jane Austen" \
  --words cet4_words.csv --out card.md
```

产出示例（`samples/sample_card.md`，实测生成）：

> **Pride and Prejudice · Jane Austen**
> It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife.
> 凡是有钱的单身汉，总想娶位太太，这已经成了一条举世公认的真理。
> 四级词：truth /truːθ/ 真理 · universally /ˌjuːnɪˈvɜːsəli/ 普遍地 · single /ˈsɪŋɡl/ 单身的 · possession /pəˈzeʃn/ 拥有；财产

## 设计

- **词表可换**：`cet4_words.csv` 只是示例词表（word,phonetic,meaning 三列）。换成六级/考研/医学英语词表，同一脚本直接产出对应标注——标注逻辑与词表解耦。
- **按原文顺序标注**：命中词按在片段中出现的顺序输出，默认上限 4 个，避免一张卡变成词表轰炸。
- **选材纪律**：英文原文只用公有领域名著（如 Project Gutenberg），译文用公版译本或自译并注明；私人读书笔记不进仓。

## 已知局限

- 分词后按原形精确匹配词表，不做词形还原：`acknowledged` 命中不了词条 `acknowledge`（示例卡里就是这一例）。需要时可先给词表补常见变形，或后续加简单词干规则。
- 译文需人工提供，工具不做机器翻译——双语卡的质量取决于译文，不让机翻污染阅读材料。

## License

MIT
