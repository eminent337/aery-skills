#!/usr/bin/env python3
"""WebVTT parsing and shared transcript formatting."""
from __future__ import annotations

import html
import math
import re
import sys
from pathlib import Path

from runtime import configure_stdio

TIME = r'(?:[0-9]{2,}:)?[0-5][0-9]:[0-5][0-9][.,][0-9]{3}'
TIMING_RE = re.compile(rf'^\s*({TIME})\s+-->\s+({TIME})(?:\s+.*)?$')
TAG_RE = re.compile(r'<[^>]*>')


class Segments(list):
    """Internal metadata without changing the public segment dictionaries."""
    def __init__(self, values=(), *, gaps=None, no_speech=False):
        super().__init__(values)
        self.gaps = list(gaps or [])
        self.no_speech = no_speech


def normalize_segments(data: object) -> Segments:
    if not isinstance(data, dict) or not isinstance(data.get('segments'), list):
        raise ValueError('expected a JSON object with a segments array')
    out = Segments()
    previous = -1.0
    for segment in data['segments']:
        if not isinstance(segment, dict):
            raise ValueError('invalid segment')
        start, end, text = segment.get('start'), segment.get('end'), segment.get('text')
        if (not isinstance(start, (int, float)) or not isinstance(end, (int, float))
                or isinstance(start, bool) or isinstance(end, bool)):
            raise ValueError('invalid segment timestamps')
        start, end = float(start), float(end)
        if (not math.isfinite(start) or not math.isfinite(end) or start < 0 or end < start
                or start < previous or not isinstance(text, str) or not text.strip()):
            raise ValueError('invalid segment timestamps or text')
        previous = start
        out.append({'start': round(start, 6), 'end': round(end, 6), 'text': text.strip()})
    out.no_speech = not out
    return out


def _seconds(stamp: str) -> float:
    return sum(float(part) * 60 ** i for i, part in enumerate(reversed(stamp.replace(',', '.').split(':'))))


def parse_vtt(path: str) -> list[dict]:
    lines = Path(path).read_text(encoding='utf-8-sig').splitlines()
    segments = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r'^(NOTE(?:\s|$)|STYLE$|REGION$)', line):
            i += 1
            while i < len(lines) and lines[i] != '':
                i += 1
            continue
        match = TIMING_RE.match(line)
        if not match:
            i += 1
            continue
        start, end = map(_seconds, match.groups())
        display = line[match.end(2):].strip()
        i += 1
        payload = []
        while i < len(lines) and lines[i] != '':
            # Recover a missing blank separator without losing the next cue.
            if TIMING_RE.match(lines[i]):
                break
            payload.append(lines[i])
            i += 1
        text = ' '.join(html.unescape(TAG_RE.sub('', part)).strip() for part in payload).strip()
        if text and end >= start:
            segments.append({'start': start, 'end': end, 'text': text, '_display': display})
    return [{k: s[k] for k in ('start', 'end', 'text')} for s in _dedupe(segments)]


def _trim_word_overlap(prev_text: str, next_text: str, min_words: int = 2) -> str:
    """Strip repeated trailing-to-leading words emitted by YouTube rolling captions."""
    prev_words = prev_text.split()
    next_words = next_text.split()
    max_k = min(len(prev_words), len(next_words))
    for k in range(max_k, min_words - 1, -1):
        if prev_words[-k:] == next_words[:k]:
            return ' '.join(next_words[k:])
    return next_text


def _dedupe(segments: list[dict]) -> list[dict]:
    """Collapse rolling/overlapping same-display duplicates; preserve repeated speech."""
    out = []
    for seg in segments:
        if out and seg['start'] <= out[-1]['end'] + 0.05 and seg.get('_display') == out[-1].get('_display'):
            previous = out[-1]
            prev_text = previous['text']
            cur_text = seg['text']
            if cur_text == prev_text or prev_text.endswith(' ' + cur_text):
                previous['end'] = max(previous['end'], seg['end'])
                continue
            if cur_text.startswith(prev_text + ' '):
                suffix = cur_text[len(prev_text):].strip()
                if not suffix:
                    previous['end'] = max(previous['end'], seg['end'])
                    continue
                cur = dict(seg)
                cur['text'] = suffix
                out.append(cur)
                continue
            trimmed = _trim_word_overlap(prev_text, cur_text, min_words=2)
            if trimmed != cur_text:
                if not trimmed:
                    previous['end'] = max(previous['end'], seg['end'])
                    continue
                cur = dict(seg)
                cur['text'] = trimmed
                out.append(cur)
                continue
        out.append(dict(seg))
    return out


def filter_range(segments: list[dict], start_seconds: float | None, end_seconds: float | None) -> list[dict]:
    if start_seconds is None and end_seconds is None:
        return segments
    lo = start_seconds if start_seconds is not None else float('-inf')
    hi = end_seconds if end_seconds is not None else float('inf')
    return [seg for seg in segments if seg['end'] >= lo and seg['start'] <= hi]


def format_transcript(segments: list[dict]) -> str:
    return '\n'.join(f"[{int(s['start']) // 60:02d}:{int(s['start']) % 60:02d}] {s['text']}" for s in segments)


if __name__ == '__main__':
    configure_stdio()
    if len(sys.argv) != 2:
        raise SystemExit('usage: transcribe.py <vtt-path>')
    print(format_transcript(parse_vtt(sys.argv[1])))
