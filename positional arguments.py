#keyword and positional arguements#google online form
'''def details(id,name,mailid):#error
    id=10
    name="rupa"
    mailid="r@gmail.com"
details()'''

'''def details(id,name,mailid):#error
    id=10
    name="rupa"
    mailid="r@gmail.com"
    print(id,name,mailid)
details()'''

'''def details(id,name,mailid):
    id=10
    name="rupa"
    mailid="r@gmail.com"
    print(id,name,mailid)
details(id,name,mailid)'''

#step-1
'''def details(id,name,mailid):
    id=10
    name="rupa"
    mailid="r@gmail.com"
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")'''#positional arguement="key"

#step-2
'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="20",name="mehar",mailid="m@gmail.com")'''

'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id="20",name="mehar",mailid="m@gmail.com")
details(id="30",name="nahi",mailid="n@gmail.com")'''

#step-3
'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id="20",name="mehar",mailid="m@gmail.com")
details(id="30",name="nahi",mailid="n@gmail.com")
details(40,"prasd","p@gmail.com")'''

#step-4
'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id="20",name="mehar",mailid="m@gmail.com")
details(id="30",name="nahi",mailid="n@gmail.com")
details(40,"prasd","p@gmail.com")
details("sekhar","s@gmail.com",60)'''

#step-5
'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id="20",name="mehar",mailid="m@gmail.com")
details(id="30",name="nahi",mailid="n@gmail.com")
details(40,"prasd","p@gmail.com")
details("sekhar","s@gmail.com",60)
details(mailid="t@gmail.com",name="tanu",id=70)'''

#Arguement2-swapping arguements
'''a=10
b=20
b,a=a,b
print(a,b)'''

'''def swap(a,b):
    print(a,b)
swap(a=10,b=20)
swap(20,10)
swap(10,20)'''

'''def swap(a,b):
    return a,b
    print(a,b.swap)
swap(a=10,b=20)'''
#method-1
'''a=10
b=20
a,b=b,a
print("a value is: ",a)
print("b value is: ",b)'''
#method-2
'''a=10
b=20
temp=a
a=b
b=temp
print("a value is: ",a)
print("b value is: ",b)'''
#method-3
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("a value is: ",a)
print("b value is: ",b)'''
#method-4
'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("after swapping a=%d,b=%d" %(a,b))
print("after swapping a=%f,b=%f" %(a,b))
print("after swapping a=%.f,b=%.f" %(a,b))
print("after swapping a=%.2f,b=%.2f" %(a,b))
print("after swapping a=%.3f,b=%.3f" %(a,b))'''

#Arguement2-default arguement
#step-1
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("sugar",100)'''

#step-2
'''def Grocery(item="rice",price=15000):
    print("item is %s" %item)
    print("price is %f" %price)
Grocery()'''

#steo-3
'''def Grocery(item,price=500):
    print("item is %s" %item)
    print("price is %f" %price)
Grocery("dhal")'''

#step-4
'''def Grocery(item="oil",price):
    #non-default auguements follows default arg
    print("item is %s" %item)
    print("price is %f" %price)
Grocery(6000)'''

#cake, price,quantity
#step-1
'''def Grocery(cake,price,quantity):
    print("item is %s" %item)
    print("price is %.2f" %price)
    print("quantity is %s" %quantity)
Grocery("choco",500,"2k")'''

#step-2
'''def Grocery(cake="almond",price=1500,quantity="1k"):
    print("item is %s" %item)
    print("price is %f" %price)
    print("quantity is %s" %quantity)
Grocery()'''

#step-3
'''def Grocery(cake,price=500,quantity="3k"):
    print("item is %s" %item)
    print("price is %f" %price)
    print("quantity is %s" %quantity)
Grocery("oreo")'''

#step-4
'''def Grocery(cake="berry",price,guatity="2k"):
    #non-default auguements follows default arg
    print("item is %s" %item)
    print("price is %f" %price)
    print("quantity is %s" %quantity)
Grocery(6000)'''
