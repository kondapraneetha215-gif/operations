Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a//2)
1
print(a/b)
0.5
print(a**b)
16
print(a%b)
2

#assignment
a=3
b=6
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
9
a
9
a-=2

a
7
a*=2
a
14
a//=3
a
4
a/=2
a
2.0
a**=6
a
64.0
a%=2
a
0.0
a+=6
a
6.0
b
6
b+=4
b
10
b-=2
b
8
b*=4
b
32
b//=3
b
10
b/=2
b
5.0
b**=2
b
25.0
b%=2
b
1.0

#comparision

a=2
b=6
a>b
False
a<b
True
b<a
False
b>a
True
a<=b
True
b>=a
True
a!=b
True
a==b
False
a=6
b=6
a==b
True

#logical
a=6
b=3
a<b and b>a
False
a<b and b<a
False
a>b and b<a
True
a<=b and b>=a
False
a=5
b=9
a<=b and b>=a
True
a>=b and b<=a
False
a>=b or b>=a
True
a<=b or b<=a
True
not true
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
not True
False
not False
True
a=4
b=5
a!=b and a==b
False
a!=b or a==b
True

#identify
a=5
if type(a) is int: print("true")

true
>>> if type(a) is not int: print("its not int")
... 
>>> 
>>> b=2.5
>>> if type(b) is float: print("true")
... 
true
>>> if type(b) is not float: print("its not float")
... 
>>> c='code'
>>> if type(c) is str: print("true")
... 
true
>>> if type(c) is not str: print("its not str")
... 
>>> #membership
>>> a=4,5,6,7,8,9,10,11,12
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 15 in a: print
... 
>>> if 15 in a: print(15)
... 
>>> if 15 not in a: print(15)
... 
15
>>> if 7 in a: print(7)
... 
7
>>> 
>>> #bitwise
>>> a=4
>>> b=6
>>> bin(4)
'0b100'
>>> bin(6)
'0b110'
>>> a&b
4
>>> a|b
6
>>> a^b
2
>>> a~b
SyntaxError: invalid syntax
>>> a<<b
256
>>> a>>b
0
