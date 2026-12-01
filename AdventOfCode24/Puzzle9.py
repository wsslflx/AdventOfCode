filename = "Input9_test.txt"

# Replace 'numbers.txt' with the path to your file
with open(filename, 'r') as f:
    data = f.read()  # Read the entire file as a single string
data = data.strip()
numbers = [int(ch) for ch in data]

numbers_test = [1, 2, 3, 4, 5]


def split_array(array):
    index_array = []
    space_array = []
    for i in range(len(array)):
        if i % 2 == 0:
            index_array.append(array[i])
        else:
            space_array.append(array[i])

    return index_array, space_array


def index_space_switch(index_arr, space_arr):
    final = []
    i = 0
    while i < len(index_arr):
        n = 0
        while n < index_arr[i]:
            print("First", i)
            final.append(i)
            n += 1
        if i == len(index_arr) - 1:
            break

        m = 0
        while m < space_arr[i]:
            if index_arr[len(index_arr) - 1] == 0:
                index_arr.pop()
            print("Second", len(index_arr) - 1)
            final.append((len(index_arr) - 1))
            index_arr[len(index_arr) - 1] -= 1
            m += 1
        i += 1
    return final


def calculate_proofSum(final_array):
    sum = 0
    for i in range(len(final_array)):
        if final_array[i] != ".":
            sum += (final_array[i] * i)
    return sum

def second_try(input):
    sorted_with_dot = []
    i = 0
    index = 0
    while i < len(input):
        if i % 2 == 0:
            n = 0
            while n < input[i]:
                sorted_with_dot.append(index)
                n += 1
            index += 1
        else:
            n = 0
            while n < input[i]:
                sorted_with_dot.append(".")
                n += 1
        i += 1
    return sorted_with_dot

def replace_dot(sorted_with_dot):
    i = 0
    sorted_array = []
    while i < len(sorted_with_dot):
        if sorted_with_dot[i] != ".":
            sorted_array.append(sorted_with_dot[i])
        else:
            dot = True
            while dot:
                if sorted_with_dot[len(sorted_with_dot) - 1] == ".":
                    sorted_with_dot.pop()
                else:
                    dot = False
            sorted_array.append(sorted_with_dot[len(sorted_with_dot) - 1])
            sorted_with_dot.pop()
        i += 1
    return sorted_array

def find_spot(index_arr, space_arr):
    sorted = []
    i = 0
    while i < len(index_arr):
        n = 0
        while n < index_arr[i]:
            sorted.append(i)
            n += 1

def create_2d_array(index_arr, space_arr):
    i = 0
    final_array = []
    while i < len(index_arr):
        final_array.append([index_arr[i], i])
        if i < len(space_arr):
            final_array.append([space_arr[i], "."])
        i += 1
    return final_array

def move_files(index_value_arr):
    i = 1
    while i < len(index_value_arr):
        if index_value_arr[len(index_arr) - i][1] != ".":
            # print(index_value_arr[len(index_value_arr) - i][1])
            for j in range(len(index_value_arr)):
                if index_value_arr[j][1] == "." and index_value_arr[j][0] >= index_value_arr[len(index_arr) - i][0] \
                        and ((len(index_arr) - i) > j):
                    index_value_arr[j][0] -= index_value_arr[len(index_arr) - i][0]
                    index_value_arr.insert(j, index_value_arr[len(index_arr) - i])
                    index_value_arr[len(index_arr) - i][1] = "."
                    break
        i += 1
    return index_value_arr

def loop_reversed(index_value_arr):
    done_list = []
    i = len(index_value_arr) - 1
    while i >= 0:
        if index_value_arr[i][1] != ".":
            if index_value_arr[i][1] not in done_list:
                done_list.append(index_value_arr[i][1])
                for j in index_value_arr[:(i - 1)]:
                    if j[1] == "." and j[0] >= index_value_arr[i][0]:

                        # insert value
                        index = index_value_arr.index(j)
                        insert_elem = index_value_arr[i]
                        space_to_delete = index_value_arr[i][0]
                        index_value_arr.insert(index, insert_elem)
                        # remove used space
                        space = j[0]
                        new_space = space - space_to_delete
                        j[0] = new_space

                        # add space, where element was
                        index_value_arr[i - 1][0] += index_value_arr[i][0]
                        index_value_arr.pop(i)
                        if i < len(index_value_arr) - 2:
                            index_value_arr[i - 1][0] += index_value_arr[i][0]
                            index_value_arr.pop(i)
                        i = len(index_value_arr) - 1
                        break
            else:
                i -= 1
        else:
            i -= 1

    """
    for elem in reversed(index_value_arr):
        if elem[1] != ".":
            index = index_value_arr.index(elem)
            for j in index_value_arr[:index]:
                if j[1] == "." and j[0] >= elem[0]:
                    insert_elem = [elem[0], elem[1]]
                    insert_index = index_value_arr.index(j)
                    index_value_arr.insert(insert_index, insert_elem)
                    j[0] -= elem[0]
                    index_value_arr[index - 1][0] += elem[0]
                    # index_value_arr.pop(index)
            """
    return index_value_arr
def translate_array(sorted_array):
    final = []
    for i in range(len(sorted_array)):
        n = 0
        while n < sorted_array[i][0]:
            final.append(sorted_array[i][1])
            n += 1
    return final

def combine_spaces(i):
    for current, next_element in zip(index_value_arr, index_value_arr[1:]):
        if current[1] == next_element[1]:
            current[0] += next_element[0]
            index_value_arr.pop(index_value_arr.index(next_element))
    """
    for i in index_value_arr:
        if i[1] == "." and i+1[1] == ".":
            i[0] += i+1[0]
            index_value_arr.pop(index_value_arr.index(i))
    if index_value_arr[i - 1][1] == "." and index_value_arr[i][1] == ".":
        index_value_arr[i - 1][0] += index_value_arr[i][0]
        index_value_arr.pop(i)
    """

index_arr, space_arr = split_array(numbers)
index_value_arr = create_2d_array(index_arr, space_arr)



# sorted_array = (move_files(index_value_arr))
# final = translate_array(sorted_array

