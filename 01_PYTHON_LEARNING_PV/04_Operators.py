# Operators
# 1. Arithmetic Operators
#  Addition (+)
#  Substration (-)
#  Multiplication (*)
#  Division (\) -> 10/2 => 5 -> quotient
#  Modulus (%) -> 10%2 => 0 -> Remainder
#  Floor Division (\\)
#  Exponenet 
#  Ceil

# 2.Comparison Operator
#  It is used to compare 2 values and will give always 
#  return True or Flase
# Ex: 
a = 100
b = 200
print(a == b)
print(a!=b)
print(a<b)
print(a>b)
print(a>=b)
print(a<=b)

#  3.Logical Operators
# and 
# or 

# Truth table for AND
# A     B       Output
# True  True    True
# True  False   False
# False True    False
# False False   False

# Ex: 
a = 100
b = 200
c = 300

# // False
print(a>=b and c<=b) 

# // True
print(a<=b and c>=b) 

# Truth table for OR
# A     B       Output
# True  True    True
# True  False   True
# False True    True
# False False   False

# // True
print(a<=b or c<=b) 

# // True
print(a<=b or c>=b) 