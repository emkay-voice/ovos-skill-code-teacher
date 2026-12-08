# 9. Reading code

*Level 3 · grade 4 to grade 10 · say "let's practise reading code"*

> Now some real Python, the language Emkay's skills are written in. I write a few lines on the screen – read them, and tell me what Emkay says.

**Levels:** *basic* from grade 4, *more* from grade 5, *hard* from grade 7

## The programs

A few lines of Python on the screen, and one question: what does Emkay say? The numbers and words change every time; here is one of each kind, as the teacher says it. On the screen it looks like this:

![The code on the board](../images/read-loop.svg)

### Basic – from grade 4

```python
x = 1
x = x + 5
self.speak(str(x))
```

> **Teacher:** What number does Emkay say?  
> **Right answer:** 6  
> **Then:** x starts as 1. Then 5 is added to it – and that's what Emkay says.

### Basic – from grade 4

```python
for i in range(4):
    self.speak("Hi")
```

> **Teacher:** How many times does Emkay say Hi?  
> **Right answer:** 4  
> **Then:** range(4) counts 4 times – so the line inside the loop is done 4 times.

### More – from grade 5

```python
names = ["Anna", "Bo"]
for name in names:
    self.speak(name)
```

> **Teacher:** How many names does Emkay say?  
> **Right answer:** 2  
> **Then:** The list has 2 names, and the loop says each of them once.

### More – from grade 5

```python
a = 9
b = 4
if a > b:
    self.speak("yes")
else:
    self.speak("no")
```

> **Teacher:** Does Emkay say yes or no?  
> **Right answer:** Yes  
> **Then:** Is 9 bigger than 4? If it is, Emkay says the line under if – if not, the line under else.

### Hard – from grade 7

```python
for i in range(2):
    for j in range(3):
        self.speak("Hooray")
```

> **Teacher:** How many times does Emkay say Hooray?  
> **Right answer:** 6  
> **Then:** The inner loop says Hooray 3 times – and the outer loop does that 2 times. 2 times 3.

### Hard – from grade 7

```python
total = 0
for i in range(1, 5):
    total = total + i
self.speak(str(total))
```

> **Teacher:** What number does Emkay say at the end?  
> **Right answer:** 10  
> **Then:** The loop goes from 1 up to 4, and each number is added to total – 1 plus 2 plus … up to 4.

**Known mistakes** – when the child gives one of these answers, the teacher says:

- Careful – range starts at 0 and stops just before the number. Count the times again.
- The loops are inside each other, so it isn't plus: each time round the outer loop, the inner one runs all its times.
