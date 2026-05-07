import re
import shutil
from pathlib import Path


class MissingFiles(Exception):
    pass


def import_pngs(src_dir: Path, dst_dir: Path, expected_pattern: str,
                expected_count: int | None = None) -> list[Path]:
    src_dir = Path(src_dir)
    dst_dir = Path(dst_dir)
    dst_dir.mkdir(parents=True, exist_ok=True)
    pat = re.compile(expected_pattern)

    matched = sorted([p for p in src_dir.glob("*.png") if pat.match(p.name)])
    if expected_count is not None and len(matched) != expected_count:
        raise MissingFiles(
            f"expected {expected_count} PNGs in {src_dir} matching {expected_pattern!r}, "
            f"got {len(matched)}: {[p.name for p in matched]}"
        )

    moved = []
    for p in matched:
        target = dst_dir / p.name
        shutil.move(str(p), str(target))
        moved.append(target)
    return moved
