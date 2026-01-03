dictionary1={"1":"Apple",
             "2":"Mango"
             }
print(list(dictionary1.keys())[1])  # this gives the key of given index 
dic2={"4":"cherry",
      "5":"cheku"
      }
dictionary1.update(dic2)
print("After updating", dictionary1)
