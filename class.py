class Calculator :
    def add (self,a,b):
        print(a+b)

    def sub (self,a,b):
        print(a-b)

    def mult (self,a,b):
        print(a*b)

    def div (self,a,b):
        print(a/b)

    def flrdiv(self,a,b):
        print(a//b)

    def mod(self,a,b):
        print(a%b)

    def power(self,a,b):
        print(a**b)

cla1 = Calculator()
cla2 = Calculator()

#calling clac1

cla1.add(13,17)  
cla1.sub(13,17)
cla1.mult(13,17)
cla1.div(8,4)
cla1.flrdiv(8,4)
cla1.mod(13,17) 
cla1.power(13,17)


# calling cla2

cla2.add(13,17)  
cla2.sub(13,17)
cla2.mult(13,17)
cla2.div(8,4)
cla2.flrdiv(8,4)
cla2.mod(13,17) 
cla2.power(13,17)

# adding model_no , made_in, color, and discount variables cla1 and cla2:

cla1.model_no = ' BMW M4'
cla1.made_in = 'Germany'
cla1.color = 'red'
cla1.discount = 'No discount'


cla2.model_no = 'Ferari F80'
cla2.made_in = 'itali'
cla2.color = 'yellow' 
cla2.discount = 'No discount'


print (cla1.model_no)
print(cla1.discount)

print(cla2.made_in)
print(cla2.color)

# Describe SELF:
# 1.it is a keyword used to refer object.
# 2. first patrameter  is always self and there is no need to pass argument to self.
# 3. it is used to call methods within the class.





        