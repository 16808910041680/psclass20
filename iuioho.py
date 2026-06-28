import random as rnd
array = [rnd.randint(1, 100) for _ in range(5)]
print ("Original array:", array)
start, end = 0, len(array) - 1

while start < end:
    array[start], array[end] = array[end], array[start]
    start += 1
    end -= 1

print ("Reversed array:", array)

array = [rnd.randint(1, 100) for _ in range(8)]
print ("Original array:", array)

n,i = 3,0
while i < len(array):
    start, end = i, min(i+n-1, len(array)-1)
    while start < end:
        array[start], array[end] = array[end], array[start]
        start += 1
        end -= 1
    i += n

print ("Reversed array in groups of 3:", array)

array = [rnd.randint(1, 100) for _ in range(5)]
print ("Original array:", array)

for _ in range (int(input("Enter the number of left rotations: "))):
    temp = array[0]
    for i in range(len(array)-1):
        array[i] = array[i+1]
    array[len(array)-1] = temp

print ("Array after left rotation:", array)

array = [rnd.randint(1, 100) for _ in range(15)]
print ("Original array:", array)
max_right = array[-1]
leaders = [max_right]
for i in range (len(array)-2, -1, -1):
    if array[i] > max_right:
        max_right = array[i]
        leaders.append(max_right)
leaders.reverse()
print ("Leaders in the array:", leaders)


