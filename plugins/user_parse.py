import csv

def read_user(user_id):
    user_decrypted = []
    with open("users/"+user_id+'.csv', 'rb') as csvfile:
        try:
            reader = csv.reader(csvfile)
            for row in reader:
                user_decrypted = row
        finally:
            csvfile.close()
        return user_decrypted
