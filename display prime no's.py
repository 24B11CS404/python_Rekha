#2. program to display all prime numbers within an interval.
start=int(input("enter the starting element of the interval:"))
end=int(input("enter end element:"))
print("prime numbers between",start,"and",end,"are:")
for num in range(start,end+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break;
            else:
                print(num)
