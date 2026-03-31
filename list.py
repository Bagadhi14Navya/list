Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]:mutable:can be changed after creation
a=[1,1.1,"string",1+2j,True,False]
a
[1, 1.1, 'string', (1+2j), True, False]
type(a)
<class 'list'>
b=1
type(b)
<class 'int'>
a=[1]
type(a)
<class 'list'>
#append
a=["python","java","c","c++"]
a.append("html")
a
['python', 'java', 'c', 'c++', 'html']
a.append(["js","css"])
a
['python', 'java', 'c', 'c++', 'html', ['js', 'css']]
a.append("js","css")
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.append("js","css")
TypeError: list.append() takes exactly one argument (2 given)
#extend
a=["apple","banana","kiwi"]
a.extend(["mango","grapes"])
a
['apple', 'banana', 'kiwi', 'mango', 'grapes']
#insert
a.insert(1,"berry")
a
['apple', 'berry', 'banana', 'kiwi', 'mango', 'grapes']
#index
a.index("grapes")
5
#sort
a=["sort","white","red"]
a.sort()
a
['red', 'sort', 'white']
b=[1,11,6,5,8]
b.sort()
b
[1, 5, 6, 8, 11]
#reverse
b.reverse()
b
[11, 8, 6, 5, 1]
a.reverse()
a
['white', 'sort', 'red']
c=["c","ds","ai","ml"]
c.reverse()
c
['ml', 'ai', 'ds', 'c']
#pop
a=["html","css","js","bs"]
a.pop()
'bs'
a
['html', 'css', 'js']
a.pop(0)
'html'

a
['css', 'js']
#remove
>>> 
>>> 
>>> 
>>> 

... 
... 
>>> 

... 
... 
>>> 

>>> a.pop("js")
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    a.pop("js")
TypeError: 'str' object cannot be interpreted as an integer
>>> a.remove("js")
>>> a
['css']
>>> #clear
>>> a=["java","c","c++","python"]
>>> a.clear()
>>> a
[]
>>> a=[]
>>> a.append("navya")
>>> a
['navya']
>>> #copy
>>> a=["asha","priya","prasanna"]
>>> a.copy()
['asha', 'priya', 'prasanna']
>>> a
['asha', 'priya', 'prasanna']
>>> a="hello"
>>> len(a)
5
>>> a=["hello"}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> a=["hello"]
>>> len(a)
1
>>> a.count("hello")
1
