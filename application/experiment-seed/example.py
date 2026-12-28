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
