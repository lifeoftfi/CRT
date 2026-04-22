def number_triangle(n: int) -> str:
    result = ""
    for i in range(1, n + 1):
        line = " ".join(str(j) for j in range(1, i + 1))
        result += line
        if i < n:
            result += "\n"
    return result

if __name__ == "__main__":
    n = int(input())
    print(number_triangle(n))

#write the python code to print the sum of ele in list
a=[10,20,30,40,50]
sum=0
for i in range(len(a)):
    sum+=a[i]
print(sum)      
                #Brute Force 

a=[10,20,30,40,50]
print(sum(a))      

#Two Sum
a=[2,7,11,15]
target=9
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==target:
            print(i,j)              #0(n^2)

