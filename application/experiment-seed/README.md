<h1><img src="assets/banner.svg" width="100%" alt="Experiment Seed Setup"></h1>

Apply a run seed to Python, NumPy and available PyTorch generators.

![Run → Python → Adapters → Report](assets/architecture.svg)

## Use in your project

Copy [experiment_seed.py](experiment_seed.py) into your project. Call early in each process. Pass your imported NumPy and PyTorch modules when your experiment uses them. This affects global random state. It does not seed independent Generator instances or ensure reproducibility across devices and library versions. Set PYTHONHASHSEED before launching Python when hash ordering matters.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import experiment_seed as api

import random
from types import SimpleNamespace as NS

seeds = []
numpy = NS(random=NS(seed=seeds.append))
cudnn = NS(deterministic=False, benchmark=True)
torch = NS(manual_seed=seeds.append, backends=NS(cudnn=cudnn))
assert api.set_seed(23, numpy, torch) == ['python', 'numpy', 'torch']
first = random.random()
assert api.set_seed(23) == ['python'] and random.random() == first
assert seeds == [23, 23] and cudnn.deterministic and not cudnn.benchmark
print('Passed')
```

## Source

Adapted from [DisasterWatch · src/disasterwatch/common.py line 17](https://github.com/4Raisan/DisasterWatch/blob/0616cecb63847b350cfae42ec127819b179c3496/src/disasterwatch/common.py#L17) by Rashen Anupama (4Raisan). Inventory T217 · [MIT license](../../LICENSE).
