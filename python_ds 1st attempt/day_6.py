######LAMDA FUNCTIONS    ##################################

def double(x):
    return x*2

print(double(3))

def appl(fx,value):
    return 5 + fx(value)

double= lambda x: x*2
cube= lambda x: x**3
avg= lambda x,y,z: (x+y+z)/3



print(double(10))
print(cube(100))
print(avg(4,5,8))
print(appl(cube,2))
