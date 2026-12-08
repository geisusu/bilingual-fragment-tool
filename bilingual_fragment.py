#!/usr/bin/env python3
"""双语片段卡生成：公版名著英文原文 + 中文译文 → 标注四级词的阅读卡。

用法:
  python3 bilingual_fragment.py --en samples/pride_en.txt --zh samples/pride_zh.txt \
      --source "Pride and Prejudice · Jane Austen" --words cet4_words.csv --out card.md

逻辑: 对英文原文分词（小写、去标点），与四级词表求交集，按原文出现顺序输出
词汇标注（音标+释义）。词表是普通 CSV，可换成任意词表（四级/六级/考研/医学英语）。
"""
import argparse, csv, re, sys
from pathlib import Path

def load_words(path):
    words = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            words[row["word"].strip().lower()] = (row.get("phonetic", "").strip(), row.get("meaning", "").strip())
    return words

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--en", required=True, help="英文原文 txt（公版名著）")
    ap.add_argument("--zh", required=True, help="中文译文 txt")
    ap.add_argument("--source", default="", help="出处，如 Pride and Prejudice · Jane Austen")
    ap.add_argument("--words", default="cet4_words.csv", help="词表 CSV: word,phonetic,meaning")
    ap.add_argument("--max-words", type=int, default=4, help="最多标注几个词")
    ap.add_argument("--out", default="", help="输出 md 路径，默认打印到 stdout")
    args = ap.parse_args()

    en = Path(args.en).read_text(encoding="utf-8").strip()
    zh = Path(args.zh).read_text(encoding="utf-8").strip()
    table = load_words(args.words)

    seen, hits = set(), []
    for tok in re.findall(r"[A-Za-z']+", en):
        w = tok.lower()
        if w in table and w not in seen:
            seen.add(w)
            hits.append(w)
        if len(hits) >= args.max_words:
            break

    lines = []
    if args.source:
        lines += [f"**{args.source}**", ""]
    lines += [en, "", zh, ""]
    if hits:
        lines.append("四级词：")
        for w in hits:
            ph, mean = table[w]
            lines.append(f"- {w} {ph} {mean}".rstrip())
    else:
        lines.append("四级词：（本段无词表命中）")
    card = "\n".join(lines) + "\n"
    if args.out:
        Path(args.out).write_text(card, encoding="utf-8")
        print(f"written: {args.out}")
    else:
        sys.stdout.write(card)

if __name__ == "__main__":
    main()
