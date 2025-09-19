def reverse_num(num):
    digits = 0
    n = num
    rev_num = 0
    while n > 0:
        digits+=1
        d = n%10
        rev_num = (rev_num*10)+ d
        n//=10
    return rev_num

def check_make_palindrome(num,k):
    res = reverse_num(num)
    for i in range(k):

        if res == reverse_num(res):
            return [i,res]
        else:
            res = res + reverse_num(res)

    return [-1,-1]
print()
print(f"The result for num : 89 and k : 30 is --> {check_make_palindrome(89,30)}")
print(f"The result for num : 56 and k : 10 is --> {check_make_palindrome(56,10)}")
