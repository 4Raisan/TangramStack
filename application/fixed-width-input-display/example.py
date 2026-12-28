import fixed_width_input_display as api

field = api.InputDisplay(width=4)
assert field.append('1234') == '1234'
assert field.append('56') == '3456' and field.value == '123456'
assert field.backspace() == '2345' and field.value == '12345'
assert field.clear() == field.value == ''
assert field.backspace() == ''
print('Passed')
