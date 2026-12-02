# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
dict_values = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
s="robvbvoovbrbrrgbovgbgorgobobgogobbbrrboovrrorrrrrbgrgorbrvororbroobbbooovogrbogbrbbgrborovvooooboorbbbrbbbrbvbvobbbbbbrroogrobvvrbbbrogrbvrborrvvrobbbgbgbororrrvorrvbbbobbrvvogboroobborroogrbbbogoborborbrvrbovboovbvoobobgvbvgrobbrrborrvooovgbrrvobbbooobrrovovvbrovovrrboooroobrrbboboogogvroorborvbrorovrboooroborvrvrobbboobvooovbborvrovbooobbvoobbrobrvvovrbgrobrbrobobrbvorvrogbgvovbbgvroogbogbvrobvooggbooooooororggrbrbbrovvobvogobgoororogbrobboobrgrgoobrrorrorogbrrrvrbrbrrrrrvrrbvorborgrrrrorbvbbrbogovboooooggbooorbogrorobrgvrroogororororgggrbovoggoogbbobbgvrbobgrbvorgbrvogggrorrogrrvogorvrovogoobvobvbvvbbvgbogoobbbobgbrrobrbvboboobbvvbrgrgboorggbroovvgbbbrobovbgboobgrbrbrovrbgoobrbbgooborgbobrrvbrgvboobrorgooroovrobbrbobbobbvoobobbobgbvoobobborogrbgoooobbbbbgobborggrvboorrvvvoobovgrobvbrbobvvgobbvobvrvbbrrgboogvboobbobvbogvrobobogrgborobbbbrobrbbboogrbrgobrorbgbvvgobrrorbobbgbvogoborbvgvvbbbvorgrrorborobboborbbboorvoovvbrbgbrobrrobrogvvoorroboobrrbrrgrgvvrrvbvroroobbrorboogrrgorvboobrvgbobbvbgvvbrvoooboovr"
test_s1= "obbvb" #16
test_s2= "roygbv" #11
test_s3= "vbgyor" #30
test_s4= "vvvvvv" #35

def star_one(s, dict):
    chars = list(s)
    distance=0
    current_position="r"
    current_value=0
    for char in chars:
        value_char = dict.get(char)
        if current_position == char:
            distance+=6
        elif current_value < value_char:
            distance+=abs(value_char - current_value)
        elif current_value > value_char:
            distance+= 6-abs(value_char - current_value)

        current_position=char
        current_value=value_char

    return distance

distance=star_one(s, dict_values)
print(distance)

def star_two(s):
    chars = list(s)
    counts = {}
    for c in chars:
        counts[c] = counts.get(c, 0) + 1
    new_order=""
    if "r" in counts:
        new_order= new_order+ "r" * max(counts.get("r"),0)
    if "v" in counts:
        new_order = new_order + "v" * max(counts.get("v"), 0)
    if "b" in counts:
        new_order = new_order + "b" * max(counts.get("b"), 0)
    if "g" in counts:
        new_order = new_order + "g" * max(counts.get("g"), 0)
    if "y" in counts:
        new_order = new_order + "y" * max(counts.get("y"), 0)
    if "o" in counts:
        new_order = new_order + "o" * max(counts.get("o"), 0)
    return new_order

test_s5= "vrvbvg" #33
test_s6= "groovyyoyo" #55
test_s7= "roygbvroygbvroygbv" #106
print(star_one(star_two(s), dict_values))