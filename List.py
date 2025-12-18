#q1
count = 0
l1 = [5,7,3,9,6]
max = l1[0]
for i in range(len(l1)):
    if(l1[i]>max):
        count = count + 1
print(count)
#q2
s = "bcdfae"
if(s=="a" or s=="e"or s=="i"or s=="o"or s=="u"):
    print(s.index())

#q3
l = [1,2,3,4]
l3 = l.reverse()
print(l)
#q4
list = [1,2,3,4,5]
c1 = 0 #Odd
c2 = 0 #even
for i in range(len(list)):
    if(list[i]%2==0):
      c2 = c2 + 1
    else:
      c1 = c1 + 1
print(c1)
print(c2)

#q5
list1 = [2,10,3,7]
max = list1[0]
for i in range(len(list1)):
   if(list1[i]>max):
      print("Maximum element is",max)
   else:
      print("Minimum ")
#q6
s3 = "abcdef"
print(s3[::2])
#q7
list5 = [3,4,6,7,9]
for i in range(len(list5)):
   if(list5[i]%3==0):
     list6 =  list5.pop(i)
print(list6)
#q9
n = 409
sum = 0
while n > 0: 
    r = n%10
    sum = sum + r  
    n = n//10
    print(sum)
#q10
l11 = [1,2,3,3]
for i in range(len(l11)):
   if(l11[2]==l11[3]):
      print("Not increasing")
   else:
      print("Strictly increasing")
#q11
l12 = [10,5,8]
l13 = [7,5,2]
for i in range(l12):
   for i in range(l13):
      l14 = l12[i] - l13[i]
print(l14)

