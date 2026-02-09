# Reflection for Lab 3

## Part A: Analysis

### function 1:


```python
def function1(value, number):
	if (number == 0):
		return 1
	elif (number == 1):
		return value
	else:
		return value * function1(value, number-1)

Answer:
    Each call performs constant work and call itself with n - 1 or number -1
    T(n) = O(n)
```

### function 2:


```python

def recursive_function2(mystring,a, b):
	if(a >= b ):
		return True
	else:
		if(mystring[a] != mystring[b]):
			return False
		else:
			return recursive_function2(mystring,a+1,b-1)

def function2(mystring):
	return recursive_function2(mystring, 0,len(mystring)-1)

Answer:
    Each call compare two characters and than reduces the problem by 2
    T(N) = O(n)

```

### function 3 (optional):


```python
def function3(value, number):
	if (number == 0):
		return 1
	elif (number == 1):
		return value
	else:
		half = number // 2
		result = function3(value, half)
		if (number % 2 == 0):
			return result * result
		else:
			return value * result * result
        
Answer:
    Function reduces the problem by half each time
    t(n) = O(log(n))

```

## Part C reflection

Answer the following questions

1. Describe the process of analyzing recursive functions.  How does it differ from from analyzing non-recursive functions?  How is it the same?
2. Described what you learned in the implementation for the linked lists.  What approach did you take?  What bugs did you find most difficult to fix.

Answer:
    the difference between non-recursive and recursive function is 
    in non-recursive function we count loop and statement, whereas
    is recursive I would check how much work is done per call, determine
    how much the input size shrink


