1. Formulas for precision, recall and F1. Solve the example from the exam (where TP=8, FP=2, FN=8) step by step.
2. What are bias and variance? Explain them using the examples of k=1 and k=51.
3. What is data leakage? Provide an example.
4. Why do generators save memory?
5. Execute and run B2, B5 and B7 from the exam now. Write down the actual output and explain in one sentence why your prediction was incorrect.

Answers:

1.  Formulas:

- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- F1 = 2 x Precision x Recall / (Precision + Recall)

Solved examples:

- Precision = 8 / (8 + 2) = 0.8
- Recall = 8 / (8 + 8) = 0.5
- F1 = 2 x 0.8 x 0.5 / (0.8 + 0.5) = 8 / 13

2.

- Bias (Underfitting): Happens when a model is too simple to capture the real pattern in the data. It leads to errors on training and test sets.
- Variance (Overfitting): Happens when a model is too complex and memorizes random noise in the training data. So it performs well on training data but not on new and unseen data.
- k=1: The model is only capable of looking at 1 neighbour so it is capturing and memorizing random noises. So it is overfitting.
- k=51: The model captures and looks at 51 nearest neighbours which is leading to the model capturing less data than it should be. So it is underfitting. (On a dataset with 3 species. Each with 50 samples. 150 samples in total.)

3.  Data leakage happens when data from the test set accidentally enters the training set. Which leads to the model having more accurate predictions on test set than it will be in the real world.

4.  Generators save memory because they compute and yield only one item at a time rather than storing all the data in RAM at once.

5.

- B2 =

```python
def numbers():
    print("start")
    yield 1
    yield 2

g = numbers()
print("created")
print(next(g))
print(list(g))
```

The output is:

```python
created
start
1
[2]
```

generator object gets created first and it's assigned to the variable called "g".
Then it prints "created".
Then it prints "start" and the first yield in the function.
Next and the final step is listing the second yield. Which outputs [2].

My prediction was wrong because I thought print(list(g)) will output [s, t, a, r, t]
But it was just [2].

- B5 =

```python
def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

@shout
def greet(name, punct="!"):
    return "hi " + name + punct

print(greet("selim", punct="?"))
```

The output is:

```python
HI SELIM?
```

greet function is decorated by shout which uppercases everything given in its parameter.
So it'll uppercase hi + selim + ?

My prediction was wrong because I thought it would only uppercase the given parameters on \*args and \*\*kwargs. But it includes "hi " as well.

- B7 =

```python
for i, (a, b) in enumerate(zip([1, 2, 3], "ab"), start=1):
    print(i, a * b)
```

The output is:

```python
1 a
2 bb
```

Normally (if start was not given) i should be 0. But it's given as 1. And (a, b) is going to take 1 item from each zipped in the zip built-in function.
So, for loop will be executed 2 times. First will be i = 1, a = 1, b = a. This outputs 1 a.
Second iteration: i = 2, a = 2, b = b. This outputs 2 bb.

My prediction was wrong because I thought string and integer could not be multiplied. And let's say it would, this should output as let's say 2a. But it was false. An integer and a string can be multiplied: it repeats the string. But not in a mathematical way.
