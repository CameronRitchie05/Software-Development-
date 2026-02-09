setA = {1, 2, 3}
setB = {1,2}

#IS included in set A,B = TRUE
print("1st section: ", setB.issubset(setA))
print("2nd section: ", setB.issuperset(setB))

#IS NOT included in set A = TRUE
setC = {4, 5}
print(setA.isdisjoint(setC))
# COPIES setA
copyset = setA.copy()
print(copyset)

colours = ("red", "green", "blue", "yellow", "purple",)
#prints various colours on the list
print(colours[0])
print(colours[-1])
print(colours[1:4])
print(colours[:3])
print(colours[2:])

#prints and concatenates the numbers
tupleA = (1, 2, 3)
tupleB = (4, 5, 6)
combined =tupleA +tupleB
print(combined)

# repeats the tuple 3 times
repeated = tupleA * 3
print(repeated)

# asks if the number is in the tuple true/false
print(2 in tupleA)
print(7 in tupleA)

#prints the default dictionary
emptydict = {}
emptydict = dict()


person = {"name":"Ali","age":25, "City":"hull"}
squares = {1:1,2:4, 3:9, 4:16}

print(squares)
fromList = dict([("a", 1),("b",2),("c",3)])
print(fromList)
value = person.pop("age", "city")
print(value)