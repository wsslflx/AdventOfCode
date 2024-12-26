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
            final.append(i)
            n += 1

        if i < len(space_arr) - 1:
            space = space_arr[i]
            m = 0
            while m < space:
                if index_arr[len(index_arr) - 1] == 0:
                    index_arr.pop()
                final.append((len(index_arr) - 1))
                index_arr[len(index_arr) - 1] -= 1
                m += 1
        i += 1
    return final


def calculate_proofSum(final_array):
    sum = 0
    for i in range(len(final_array)):
        sum += (final_array[i] * i)
    return sum

index_arr, space_arr = split_array(numbers)
final = (index_space_switch(index_arr, space_arr))
proof = calculate_proofSum(final)

