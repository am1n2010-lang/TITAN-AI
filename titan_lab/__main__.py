"""Run the offline demonstration on fictional observations."""
import json
import math
from .handoff import Handoff
from .statistics import max_drawdown


def analyze(values):
    task = Handoff('demo-001', 'validator', {'dataset': 'fictional observations', 'count': len(values)})
    if len(values) < 2 or any(not math.isfinite(v) or v <= 0 for v in values):
        task.open.append('At least two positive finite observations are required.')
        return task.to('reviewer').as_dict()
    task.evidence.append({'source': 'synthetic fixture', 'check': 'positive finite observations', 'status': 'PASS'})
    task.to('statistics')
    task.evidence.extend([{'source': 'synthetic fixture', 'minimum': min(values), 'maximum': max(values)},
                          {'source': 'synthetic fixture', 'largest peak-to-trough decline (%)': round(max_drawdown(values), 4)}])
    return task.to('reviewer').as_dict()


if __name__ == '__main__':
    print(json.dumps(analyze([100, 105, 95, 110, 88, 99]), indent=2))
