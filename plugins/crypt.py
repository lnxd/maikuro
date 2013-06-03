from bz2 import compress as encrypt
from bz2 import decompress as decrypt


def reverse(data):
    end = ""
    for character in data:
        end = character+end
    return end

def en(data):
    return reverse(encrypt(reverse((data.encode("hex")))))

def de(data):
    return reverse((decrypt(reverse((data))))).decode("hex")
