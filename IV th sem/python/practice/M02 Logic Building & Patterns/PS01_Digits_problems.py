'''n = int(input("enter number: "))
count = 0
while n > 0:
    n = n // 10
print(count)    

print(len(str(n))) '''
'''n = int(input())

while n > 9:
    n = sum(map(int, str(n)))
print(n)
'''
'''
n = int(input())
counter = 0
for i in range(2, n//2+ 1):
    if n % i == 0:
        counter += 1
print("prime" if counter == 0 else "not prime" )
'''
'''
start = int(input())
end = int(input())
for i in range(start, end + 1):
    counter = 0
    for i in range(2,n//2+1):
        if n % i  == 0:
            counter += 1
    if counter == 0:
        print(n, end = " ")
'''
n = int(input())
if n < 0:
    print("no factorial for -ve")
elif n == 0 or n == 1:
    print(1)
else:
    fact = 1
    for i in range(2, n + 1):
        fact *= i
    print(fact)
'''
'''
a = int(input())
b = int(input())
while b:
    a, b = b, a % b
print(a) 

import math
print(math.gcd(a,b))\
 