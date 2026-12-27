#!/usr/bin/env python3
"""Let the SUSFS 5.10 patch apply to kernels from 5.10.276 on.

5.10.276 added an error check after vfs_getattr() in vfs_statx() (fs/stat.c),
so one SUSFS hunk no longer fits. Run "pre" before applying the SUSFS patch
to take the check out, and "post" afterwards to put it back right after
vfs_getattr(). Kernels without the check are left untouched.

Usage: susfs_compat.py pre|post <kernel dir>
"""
import pathlib
import sys

GETATTR = "\terror = vfs_getattr(&path, stat, request_mask, flags);\n"
CHECK = "\tif (error)\n\t\tgoto out_path;\n"
NEW = GETATTR + CHECK + "\tstat->mnt_id = real_mount(path.mnt)->mnt_id;\n"
OLD = GETATTR + "\tstat->mnt_id = real_mount(path.mnt)->mnt_id;\n"
SUSFS_AFTER = GETATTR + "#ifdef CONFIG_KSU_SUSFS_SUS_KSTAT\n"
MARKER = pathlib.Path(".susfs_statx_check_removed")


def main() -> int:
    mode, kdir = sys.argv[1], pathlib.Path(sys.argv[2])
    stat_c = kdir / "fs" / "stat.c"
    marker = kdir / MARKER
    src = stat_c.read_text()

    if mode == "pre":
        if src.count(NEW) == 1:
            stat_c.write_text(src.replace(NEW, OLD))
            marker.touch()
            print("susfs_compat: took the 5.10.276 vfs_statx error check out of fs/stat.c")
        else:
            print("susfs_compat: fs/stat.c needs no change")
        return 0

    if mode == "post":
        if not marker.exists():
            return 0
        if src.count(SUSFS_AFTER) != 1:
            print("susfs_compat: SUSFS vfs_statx hunk not found; cannot restore the error check", file=sys.stderr)
            return 1
        stat_c.write_text(src.replace(SUSFS_AFTER, GETATTR + CHECK + "#ifdef CONFIG_KSU_SUSFS_SUS_KSTAT\n"))
        marker.unlink()
        print("susfs_compat: restored the vfs_statx error check after vfs_getattr()")
        return 0

    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
