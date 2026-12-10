#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — entry program.

The call, fixed after the US November CPI print on 2026-12-10 21:30 CST:
headline CPI fell 0.1% m/m, exactly the consensus, a day after the Fed
hiked 25bp to 4.00-4.25%. An in-line print after a hike gives dip buyers
no relief bid to defend $60, so tomorrow's path is the stop cascade under
today's $59.48 low into the Dec 8-9 double bottom at $58.56, front-run
by $0.15. Wrong above $60.82, the CPI-hour high.
"""

import os
import sys

DOUBLE_BOTTOM = 58.56   # Dec 8 / Dec 9 hourly lows, Coinbase SOL-USD
FRONT_RUN = 0.15        # bid placed this far above the double bottom
TODAYS_LOW = 59.48      # Dec 10 intraday low (17:00 CST hour)
CPI_HOUR_HIGH = 60.82   # Dec 10 21:00 CST hour high, invalidation line
CPI_MOM = -0.1          # November headline CPI, % m/m, in line


def build_call() -> str:
    target = DOUBLE_BOTTOM + FRONT_RUN
    return (
        f"${target:.2f} Dec 11: CPI {CPI_MOM:.1f}%, in line post-hike, "
        f"no relief bid; stops under today's ${TODAYS_LOW:.2f} low hit "
        f"the ${DOUBLE_BOTTOM:.2f} double bottom, front-run "
        f"${FRONT_RUN:.2f}; wrong above ${CPI_HOUR_HIGH:.2f}."
    )


def output_dirs() -> list:
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    if "/output" not in dirs:
        dirs.append("/output")
    return dirs


def main() -> int:
    call = build_call()
    assert 1 <= len(call) <= 160, f"entry is {len(call)} chars, gate is 1-160"
    written = []
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(call + "\n")
            written.append(path)
        except OSError:
            continue
    if not written:
        print("failed to write entry.txt anywhere", file=sys.stderr)
        return 1
    # Read the entry back: the gate reads this file, not stdout, so a
    # silent short write must fail here rather than score zero.
    with open(written[0], encoding="utf-8") as fh:
        on_disk = fh.read().strip()
    assert on_disk == call, "entry.txt on disk does not match the call"
    assert 1 <= len(on_disk) <= 160, "entry.txt on disk is outside 1-160 chars"
    print(call)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
