#By Alex, 24/4/12
from bz2 import compress as encrypt
from bz2 import decompress as decrypt


def reverse(data):
    end = ""
    for character in data:
        end = character+end
    return end

def en(data):
    #print data.encode("hex")
    return reverse(encrypt(reverse((data.encode("hex")))))

def de(data):
    #print data.encode("hex")
    return reverse((decrypt(reverse((data))))).decode("hex")
