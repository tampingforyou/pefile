import argparse
import hashlib
import json
from pathlib import Path

import pefile


def sections(path):
    result = {}
    with pefile.PE(str(path), fast_load=True) as image:
        for section in image.sections:
            name = section.Name.rstrip(b"\0").decode("ascii", "backslashreplace")
            data = section.get_data()
            if len(data) != section.SizeOfRawData:
                raise ValueError("truncated section")
            result.setdefault(name, []).append(hashlib.sha256(data).hexdigest())
    return result


def compare(before, after):
    a, b = sections(before), sections(after)
    return {
        "added": sorted(b.keys() - a.keys()),
        "removed": sorted(a.keys() - b.keys()),
        "changed": sorted(k for k in a.keys() & b.keys() if a[k] != b[k]),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare raw PE section data")
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.before, args.after), indent=2))
    except (OSError, ValueError, pefile.PEFormatError) as error:
        parser.error(str(error))
