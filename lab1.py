'''
def sum(n):
    sum=0
    while n>0:
        k=n%10
        sum=sum+k
        n=n//10
    return sum
print("sum of no.is", sum(26))
'''

'''
def max(arr):
    maxv= arr[0]
    for i in arr:
        if i>maxv:
            maxv=i
    return maxv

arr=[10,30,20,50,70,10]
print("max no. is",max(arr))'''

'''def sum(arr):
    sum=0
    for i in arr:
        sum=sum+i
    return sum
arr=[10,30,20,50,70,10]
print("sum of arr", sum(arr)) '''
