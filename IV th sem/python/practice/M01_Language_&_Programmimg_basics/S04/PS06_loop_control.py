'''
for i in range (1,11):
    if i == 5;
        break 
    print(i,end=" ")
'''
password = "abc123"

for i in range(3):
    p2 = input("enter: ")
    if password== p2:
        print("Login Successful")
        break
else:
    print("Account Locked")