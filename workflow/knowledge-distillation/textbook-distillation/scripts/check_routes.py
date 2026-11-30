"""Check a textbook skill's optional routing/topics.json against its runtime files."""

import argparse
import json
import re
import sys
from pathlib import Path


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"重复的 JSON 键 {key!r}")
        result[key] = value
    return result


def check_target(root, target):
    if not isinstance(target, str) or not target.strip():
        raise ValueError("目标须为非空字符串")
    name, marker, anchor = target.partition("#")
    if not name or Path(name).is_absolute():
        raise ValueError("目标须使用包内相对路径")
    path = (root / name).resolve()
    if root not in path.parents or not path.is_file():
        raise ValueError("目标越出包目录或文件不存在")
    if marker:
        pattern = r"""<a\s+id=(["'])""" + re.escape(anchor) + r"""\1\s*>\s*</a>"""
        if not anchor or len(re.findall(pattern, path.read_text(encoding="utf-8"))) != 1:
            raise ValueError("需要一个唯一的显式锚点")


def check_routes(root):
    data = json.loads(
        (root / "routing/topics.json").read_text(encoding="utf-8"),
        object_pairs_hook=unique_keys,
    )
    if not isinstance(data, dict) or not data:
        raise ValueError("索引须包含至少一个主题")
    count = 0
    for topic, levels in data.items():
        if not topic.strip() or not isinstance(levels, dict) or "quick" not in levels:
            raise ValueError(f"{topic!r} 缺少主题名称或 quick 层")
        for level, targets in levels.items():
            if level not in {"quick", "standard", "deep", "source"}:
                raise ValueError(f"{topic} 的层级 {level} 无法识别")
            if not isinstance(targets, list) or not targets:
                raise ValueError(f"{topic}/{level} 需要非空的目标列表")
            for target in targets:
                try:
                    check_target(root, target)
                except (ValueError, OSError) as error:
                    raise ValueError(f"{topic}/{level} {target!r} — {error}") from error
                count += 1
    return len(data), count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_directory", type=Path)
    args = parser.parse_args()
    try:
        topics, targets = check_routes(args.skill_directory.resolve())
    except (ValueError, OSError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"已核对 {topics} 个主题中的 {targets} 个文件或条目指针")
    return 0


if __name__ == "__main__":
    sys.exit(main())
