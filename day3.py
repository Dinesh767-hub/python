'''
#literals-->these are the constants assigned to a variables
name = 'codegnan'
age = 9
price = 45.54
validation=True
print(price)
print(type(price))
print (type(True))#returns the datatype of an object

#punctators -->they help us in storing the data -->
#examples-->(),{},[]
#[]-->Lists,()-->tuples,{}-->dictionaries and sets


#operators-->operators perform operations over operands
#+,-,*,/,**,%(modulus),//


price = 1250
discount = 0.10
tax=0.05
final_bill=(price - (price*discount))
new_bill=final_bill+(final_bill*tax)
print(new_bill)

#datatypes--> built in datatypes -->numeric datatypes,boolean datatypes
#None type,sequences(Collections)-->strings,Lists,Tuples,Sets<dictionaries
#(mapping)
#python by default allows type (Implict)


#numeric--> int,float,complex
#integers-->fixed quantites0-9-->10
age =22
print (age)
print(type(age))
#float -->discount,prices,temp,pressure,power,measurement...
measurement=100.84
temperature=40.08
pressure=7.5
rainfall=10.5
print(rainfall)
print(type(rainfall))

i4=23
#data=2+i3#to avoid name errors
#print(data)
#complex-->real and imaginary
#so i is not needed we use j
data=2+4j
print(data)
print(type(data))


#boolean-->validations True/False
valid=True
print (valid)
print(type(valid))


#typecasting-->converting one type to anothertype
#int-float,complex,bool
#every built-in datatype is a built-in function
age = 22
b=float(age)
print(b)
c=float()
print (c)
d =complex(age)
print(d)
e=bool (age)
print(e)

#float-int,complex,bool
measurement=100.84
b=int(measurement)
print(b)
c=complex(measurement)
print(c)
d=bool(measurement)
print(d)

#boolean-->int,float,complex
value = True
b=int(value)
print(b)
c =complex(value)
print(c)
d=float(value)
print(d)
'''
