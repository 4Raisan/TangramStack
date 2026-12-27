import json


def stream(response):
    chunk = {k: response[k] for k in ('id', 'created', 'model') if k in response}
    chunk['object'] = 'chat.completion.chunk'
    chunk['choices'] = []
    for index, choice in enumerate(response['choices']):
        delta = choice['delta'] if 'delta' in choice else choice['message']
        chunk['choices'].append({'index': choice.get('index', index),
                                 'delta': delta, 'finish_reason': choice.get('finish_reason')})
    return 'data: ' + json.dumps(chunk, allow_nan=False) + '\n\ndata: [DONE]\n\n'
