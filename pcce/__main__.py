import argparse
import json
from pathlib import Path
from .core import Catalogue

def main():
    p = argparse.ArgumentParser(description='Validate a product configuration')
    p.add_argument('catalogue')
    p.add_argument('configuration')
    a = p.parse_args()
    try:
        config = json.loads(Path(a.configuration).read_text())
        result = Catalogue.load(a.catalogue).validate(config['quantities'],config['limits'])
    except (ValueError, KeyError, TypeError, OSError) as exc:
        p.exit(2, f'Input error: {exc}\n')
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if result['valid'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
