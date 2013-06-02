import csv

def read_user(user_id):
    user_decrypted = []
    with open(user_id+'.csv', 'rb') as csvfile:
        try:
            reader = csv.reader(csvfile)
            for row in reader:
                user_decrypted = row
        finally:
            csvfile.close()
        return user_decrypted

"""
user_information = read_user('1')
print user_information

last_name  = user_information[0]
first_name = user_information[1]
dob        = user_information[2]

print first_name, last_name, dob
"""
