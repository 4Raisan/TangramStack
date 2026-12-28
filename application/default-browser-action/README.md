<h1><img src="assets/banner.svg" width="100%" alt="Default Browser Action"></h1>

Open a configured help or documentation URL with the platform browser.

![Settings → Validate → Bind → Open](assets/architecture.svg)

## Use in your project

Copy [default_browser_action.py](default_browser_action.py) into your project. Build the callback once from a trusted help URL and an explicit set of approved hostnames. Bind the callback to your help control and use its boolean return to check whether the browser accepted launch. The browser can follow redirects after launch.

## Run the example

Use Python 3.10+. Run [the example](example.py) beside the implementation with `python example.py`. It prints `Passed` when the checks succeed.

```python
import default_browser_action as api

from unittest.mock import Mock

opener = Mock(return_value=True)
url = 'https://docs.example.test/guide'
show = api.help_action(url, {'docs.example.test'}, opener)
opener.assert_not_called()
assert show() is True
opener.assert_called_once_with(url, new=2)
for wrong in ['http://docs.example.test', 'https://docs.example.test@other.test',
              'https://docs.example.test:99/', 'https://other.test']:
    try:
        api.help_action(wrong, {'docs.example.test'}, opener)
    except ValueError:
        pass
    else:
        raise AssertionError('Disallowed URL accepted')
assert opener.call_count == 1
print('Passed')
```

## Source

Adapted from [py-Libraries · 4. Use_webbrowser_module.py line 5](https://github.com/4Raisan/py-Libraries/blob/719ced895edee1b6804870a8c74de4e38b37bfee/4.%20Use_webbrowser_module.py#L5) by Rashen Anupama (4Raisan). Inventory T236 · [MIT license](../../LICENSE).
