def fee(cents, basis_points):
    if type(cents) is not int or type(basis_points) is not int:
        raise TypeError('Use integer cents and basis points')
    if cents < 0 or not 0 <= basis_points <= 10_000:
        raise ValueError('Amount or rate out of range')
    return (cents * basis_points + 5_000) // 10_000
