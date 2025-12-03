def input_to_list(fname):
    with open(fname, "r") as file:
        input_list = file.read().split(',')
        return input_list

def part_one(input_list):
    sum = 0
    for item in input_list:
        curr = int(item.split('-')[0])
        end = int(item.split('-')[1])
        # only numbers in ranges
        while curr <= end:
            curr_len = len(str(curr))
            # only if even number and first half of num == second half
            if curr_len % 2 == 0 and str(curr)[0:int(curr_len/2)] == str(curr)[int(curr_len/2):]:
                    sum += curr
            curr += 1
    return sum

def check_num(num):
    num_digits = 1
    digit_index = 0
    # sequence cant repeat if length more than half
    while num_digits <= len(str(num)) / 2:
        # right number of digits for sequence
        if len(str(num)) % num_digits == 0:
            # prevent out of range index
            while digit_index <= len(str(num)) - num_digits:
                # check if position in number is same as sequence
                if str(num)[digit_index:digit_index + num_digits] == str(
                        num)[0:num_digits]:
                    # exit func if end reached with all matches
                    if digit_index == len(str(num)) - num_digits:
                        return True
                    # slide position in number
                    digit_index += num_digits
                else:
                    break
        # sequence not found, try again with another digit
        num_digits += 1
        digit_index = 0
    return False

def part_two(input_list):
    sum = 0
    for item in input_list:
        curr = int(item.split('-')[0])
        end = int(item.split('-')[1])
        # only numbers in ranges
        while curr <= end:
            if check_num(curr):
                sum += curr
            curr += 1
    return sum

input_list = input_to_list("input.txt")
print(part_one(input_list))
print(part_two(input_list))