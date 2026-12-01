with open("input01.txt", "r") as f:
    input = f.read().splitlines()

startpoint = 50
count = 0

#input=input[:20]
for x in input:
    #print(x)
    direction = x[0]
    number = int(x[1:])
    startpoint_old = startpoint
    
    if direction == "R":
        number_rest = number
        count += (startpoint + number_rest) // 100
        while number_rest > 99:
            number_rest = number_rest - 100
        #print(number_rest)
    
        startpoint = startpoint+number_rest
        if startpoint > 99:
            startpoint = startpoint - 100

    if direction == "L":
        number_rest = number
        count += (number_rest+startpoint) // 100 # zählt nciht wenn ergebnis kleiner 100 ist aber durch minus 0 durchquert

        if startpoint == number_rest and number_rest+startpoint>100:
            count+=1

        while number_rest > 99:
            number_rest = number_rest - 100
        
        startpoint = startpoint-number_rest
        
        if startpoint < 0:
            startpoint = 100 + startpoint

print(count)
print(startpoint)

        
