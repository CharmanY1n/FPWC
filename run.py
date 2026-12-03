"""Run an FPWC task on an authorized Android device."""

import argparse
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", help="name of the app already open on the device")
    parser.add_argument("--task_desc", help="task to perform in that app")
    parser.add_argument("--root_dir", default=".", help="parent directory for task logs")
    parser.add_argument("--grid", type=int, choices=(0, 1), default=0,
                        help="start with grid-based interaction")
    args = parser.parse_args()
    app = (args.app or input("Target app: ")).strip()
    task = (args.task_desc or input("Task description: ")).strip()
    if not app or not task:
        parser.error("provide both an app name and a task description")
    if any(char in app for char in '/\\:*?"<>|') or any(ord(char) < 32 for char in app):
        parser.error("the app name must be usable in a log directory name")

    sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
    from task_executor import Test_Agent

    return 0 if Test_Agent(task, app, root_dir=args.root_dir,
                           start_grid=bool(args.grid), app_name=app) else 1


if __name__ == "__main__":
    raise SystemExit(main())
