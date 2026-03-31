def check_login(username, password):
    if username == 'admin' and password == '1234':
        return 'PASS'
    else:
        return 'FAIL'


users = [
    ('admin', '1234'),
    ('user1', 'wrong'),
    ('admin', 'wrong')
]

for user in users:
    result = check_login(user[0], user[1])
    print(user, result)