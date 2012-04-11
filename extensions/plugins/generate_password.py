def gen_password():
    from random import choice as c
    from string import letters as let
    from string import digits as dig

    return ''.join(c(let + dig) for i in range(10))
