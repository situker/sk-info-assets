#!/usr/bin/env python3
# ─────────────────────────────────────────────
# 作者:司徒K  |  版本:V3.0  |  www.situking.com
# 本提示词由「司徒K的贾维斯」优化生成,转载请保留署名
# ─────────────────────────────────────────────
"""
chunk_transcript.py — 检测飞书妙记/飞书豆转录稿长度,并在长稿时智能分块。

用法:
    python chunk_transcript.py path/to/transcript.txt
    python chunk_transcript.py - < transcript.txt        # 从 stdin 读取
    python chunk_transcript.py --threshold 15000 --target 8000 transcript.txt

输出:JSON 到 stdout,Claude 据此决定是单次处理还是逐块处理。

返回结构:
{
  "char_count": int,
  "estimated_tokens": int,
  "strategy": "single_pass" | "chunked",
  "chunk_count": int,
  "chunks": [
    {
      "index": int,
      "content": str,
      "char_count": int,
      "time_start": "HH:MM:SS" 或 null,
      "time_end":   "HH:MM:SS" 或 null
    }
  ]
}

切分优先级(从优到劣):
  1) 飞书妙记/飞书豆的时间戳标记 [HH:MM:SS] / (HH:MM:SS) / 行首 HH:MM:SS / "发言人 HH:MM:SS"
  2) 段落空行 \n\n
  3) 句末标点 。!?.!?
  4) 硬切(不得已时)
"""

import argparse
import json
import re
import sys

# 飞书妙记/飞书豆常见时间戳形态:
#   [00:05:23]
#   (00:05:23)
#   行首  00:05:23 ...
#   发言人 00:05:23
#   司徒K  00:05:23
TIMESTAMP_RE = re.compile(
    r"\[(\d{1,2}:\d{2}:\d{2})\]"
    r"|\((\d{1,2}:\d{2}:\d{2})\)"
    r"|(?:^|\s)(\d{1,2}:\d{2}:\d{2})(?=\s|$)",
    re.MULTILINE,
)

DEFAULT_THRESHOLD = 15000  # 字符数;低于此值不分块
DEFAULT_TARGET = 8000      # 每块目标字符数


def estimate_tokens(text: str) -> int:
    """粗略估算 token 数。中文 ~1.5 char/token,英文 ~4 char/token,混合按 2.0 估。"""
    return int(len(text) / 2.0)


def find_timestamp_breaks(text: str):
    """返回所有时间戳的 (位置, 时间字符串) 列表,按位置升序。"""
    breaks = []
    for m in TIMESTAMP_RE.finditer(text):
        ts = m.group(1) or m.group(2) or m.group(3)
        if ts:
            breaks.append((m.start(), ts))
    return breaks


def collect_timestamps_in(segment: str):
    """提取一段文字中出现的所有时间戳,用于标注 chunk 的时间区间。"""
    found = []
    for m in TIMESTAMP_RE.finditer(segment):
        ts = m.group(1) or m.group(2) or m.group(3)
        if ts:
            found.append(ts)
    return found


def find_split_point(text: str, soft_min: int, hard_max: int, ts_positions: list[int]):
    """
    在 [soft_min, hard_max] 区间里找最佳切分位置。
    优先级:时间戳 > 段落空行 > 句末标点 > 硬切。
    返回切分索引(切分点之前归入当前块)。
    """
    # 1) 时间戳
    candidate = None
    for bp in ts_positions:
        if soft_min <= bp <= hard_max:
            candidate = bp  # 取最靠后的一个,使块更均匀
    if candidate is not None:
        return candidate

    # 2) 段落空行
    para = text.rfind("\n\n", soft_min, hard_max)
    if para > 0:
        return para + 2  # 跳过空行本身

    # 3) 句末标点
    for punct in ["。", "!", "?", ".", "!", "?", "\n"]:
        p = text.rfind(punct, soft_min, hard_max)
        if p > 0:
            return p + 1

    # 4) 硬切
    return hard_max


def chunk_text(text: str, target_chars: int) -> list:
    """把 text 切成若干块,每块 ≤ target_chars,在自然边界处断开。"""
    n = len(text)
    if n <= target_chars:
        return [{"content": text.strip(), "char_count": len(text.strip())}]

    ts_positions = [pos for pos, _ in find_timestamp_breaks(text)]
    chunks = []
    i = 0
    while i < n:
        end = i + target_chars
        if end >= n:
            tail = text[i:].strip()
            if tail:
                chunks.append({"content": tail, "char_count": len(tail)})
            break
        soft_min = i + int(target_chars * 0.65)
        cut = find_split_point(text, soft_min, end, ts_positions)
        piece = text[i:cut].strip()
        if piece:
            chunks.append({"content": piece, "char_count": len(piece)})
        i = cut
    return chunks


def annotate_chunks(chunks: list) -> list:
    """给每块加上 index、time_start、time_end。"""
    annotated = []
    for idx, ch in enumerate(chunks):
        timestamps = collect_timestamps_in(ch["content"])
        annotated.append(
            {
                "index": idx,
                "content": ch["content"],
                "char_count": ch["char_count"],
                "time_start": timestamps[0] if timestamps else None,
                "time_end": timestamps[-1] if timestamps else None,
            }
        )
    return annotated


def main():
    parser = argparse.ArgumentParser(
        description="检测飞书妙记/飞书豆转录稿长度,长稿时智能分块。"
    )
    parser.add_argument(
        "path",
        help="输入文件路径,使用 '-' 从 stdin 读取。",
    )
    parser.add_argument(
        "--threshold",
        type=int,
        default=DEFAULT_THRESHOLD,
        help=f"字符数阈值,低于此值不分块(默认 {DEFAULT_THRESHOLD})",
    )
    parser.add_argument(
        "--target",
        type=int,
        default=DEFAULT_TARGET,
        help=f"分块时每块目标字符数(默认 {DEFAULT_TARGET})",
    )
    args = parser.parse_args()

    if args.path == "-":
        text = sys.stdin.read()
    else:
        with open(args.path, "r", encoding="utf-8") as f:
            text = f.read()

    text = text.strip()
    char_count = len(text)
    tokens = estimate_tokens(text)

    if char_count <= args.threshold:
        result = {
            "char_count": char_count,
            "estimated_tokens": tokens,
            "strategy": "single_pass",
            "chunk_count": 1,
            "chunks": [
                {
                    "index": 0,
                    "content": text,
                    "char_count": char_count,
                    "time_start": (collect_timestamps_in(text)[:1] or [None])[0],
                    "time_end": (collect_timestamps_in(text)[-1:] or [None])[0],
                }
            ],
        }
    else:
        raw_chunks = chunk_text(text, target_chars=args.target)
        chunks = annotate_chunks(raw_chunks)
        result = {
            "char_count": char_count,
            "estimated_tokens": tokens,
            "strategy": "chunked",
            "chunk_count": len(chunks),
            "chunks": chunks,
        }

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
