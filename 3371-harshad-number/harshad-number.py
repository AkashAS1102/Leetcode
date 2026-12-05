class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
     n=0
     r=0
     num=x
     while(x!=0):
        n=x%10
        r=r+n
        x=x//10
     if(num%r==0):
        return r
     else:
        return -1

