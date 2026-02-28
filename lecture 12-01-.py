#1 fun inside another fun 
def generate_bill(amount):
    def cal_gst():
        return amount * 0.18
    total = amount + cal_gst()
    return total
print(generate_bill(500))
#------------------------------------------------------------------------------
#2 return type = another function
def generate_bill(amount):
    def cal_gst():
        return amount +(amount* 0.18)    
    return cal_gst    
m = generate_bill(500) #return type of this fun is fun()
print(m())
#=================================================================================
#passing fun as parameter
def generate_bill(m):
    return m 
def cal_gst(amount):
    return amount +(amount *0.18)
print(generate_bill(cal_gst(500)))
#--------------------------------------------------------------------------------
def cal(lst):
    n = len(lst)
    sum = 0
    for i in lst: 
        sum += i
        avg = sum/n 
        return sum , avg
lst = [int(x) for x in input().split()]
x,y = cal(lst)
print(x,y)
#----------------------------------------------------------------------------
def add(farg, *args):
    print("formal args:", farg)
    sum = 0
    for i in args:
        sum += i
    print(sum+farg)
add(5,12,23,24)
#==============================================================================
def keywords(**args):
    for k, val in args.items():
        print(k , '=' ,val)
keywords(s1 = 'py', s2 = 'C++', s3 = 'java')
#-------------------------------------------------------------------------------
#-------------------------------------------------------------------------------