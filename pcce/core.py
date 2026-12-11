"""Basic catalogue and configuration validation; no search solver."""
from dataclasses import dataclass
import json
from pathlib import Path

@dataclass(frozen=True)
class Component:
    id: str
    category: str
    cost: int
    power: int
    width: int

@dataclass(frozen=True)
class Rule:
    kind: str
    source: str
    target: str

class Catalogue:
    def __init__(self, components, rules):
        self.components = {}
        for c in components:
            if not c.id or c.id in self.components or not c.category:
                raise ValueError('invalid or duplicate component ID')
            if any(type(v) is not int or v < 0 for v in (c.cost,c.power,c.width)):
                raise ValueError('attributes must be nonnegative integers')
            self.components[c.id] = c
        self.rules = tuple(rules)
        for r in self.rules:
            if r.kind not in ('requires','excludes') or r.source not in self.components or r.target not in self.components:
                raise ValueError('invalid rule')

    @classmethod
    def load(cls, path):
        data = json.loads(Path(path).read_text())
        return cls([Component(**c) for c in data['components']], [Rule(**r) for r in data['rules']])

    def validate(self, quantities, limits):
        for key, value in quantities.items():
            if key not in self.components or type(value) is not int or value <= 0:
                raise ValueError(f'invalid selection: {key}')
        totals = {k: sum(getattr(self.components[c],k)*n for c,n in quantities.items()) for k in ('cost','power','width')}
        violations = []
        for k,v in sorted(limits.items()):
            if k not in totals or type(v) is not int or v < 0:
                raise ValueError(f'invalid limit: {k}')
            if totals[k] > v:
                violations.append(f'{k}: {totals[k]} exceeds {v}')
        for r in sorted(self.rules,key=lambda r:(r.kind,r.source,r.target)):
            if r.source in quantities and ((r.kind == 'requires' and r.target not in quantities) or (r.kind == 'excludes' and r.target in quantities)):
                violations.append(f'{r.source} {r.kind} {r.target}')
        return {'valid': not violations,'totals':totals,'violations':violations}
