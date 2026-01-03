#to change the value of existing key in the dictionary
dict1={"a":"apple","b":"mango",}
print("Before update",dict1)
key="a"
if key in dict1.keys():
    print("Key exists", end=" ")   #end=" "  necha wali or uper wali line mila ka bata ta ha
    dict1.update(a="cherry")
    print("After update", dict1)
else:
    print("Not exists")    
    