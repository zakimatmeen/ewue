import re

# re.IGNORECASE (re.I) makes the pattern match regardless of uppercase or lowercase
txt = "Hello World"
result = re.search("hello", txt, re.IGNORECASE)
print(result)  # prints the Match object because re.IGNORECASE is used

# without re.IGNORECASE the search is case-sensitive
result2 = re.search("hello", txt)
print(result2)  # None - no match

# re.IGNORECASE with re.findall
words = re.findall("hello", "Hello hello HELLO", re.IGNORECASE)
print(words)  # ['Hello', 'hello', 'HELLO']

# re.MULTILINE (re.M) makes ^ and $ match the start/end of each line
text = "first line\nsecond line\nthird line"
result3 = re.findall(r"^\w+", text, re.MULTILINE)
print(result3)  # ['first', 'second', 'third']

# re.DOTALL (re.S) makes . match any character including newline
result4 = re.search("first.*third", text, re.DOTALL)
print(result4)  # prints the Match object that spans across lines

# combining flags with | (pipe)
result5 = re.findall("^FIRST", text, re.IGNORECASE | re.MULTILINE)
print(result5)  # ['first']
