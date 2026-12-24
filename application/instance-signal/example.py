import instance_signal as api

import uuid

name = 'example.' + uuid.uuid4().hex
with api.instance(name) as poll:
    assert not poll()
    with api.instance(name) as other:
        assert other is None
    assert poll() and not poll()
with api.instance(name) as restarted:
    assert restarted is not None
print('Passed')
