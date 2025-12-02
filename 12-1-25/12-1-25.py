def parse_input_to_lines(fname):
    with open(fname, "r") as file:
        return [line.rstrip() for line in file]

def left_rot(start, n):
    new_num = start - n
    while new_num < 0:
        # basically modulo
        new_num = new_num + 100
    return new_num

def right_rot(start, n):
    new_num = start + n
    while new_num > 99:
        # basically modulo
        new_num = new_num - 100
    return new_num

def part_one():
    curr = 50
    zero_count = 0
    for line in lines:
        num = int(line[1:])
        if line[0] == "L":
            curr = left_rot(curr, num)
        else:
            curr = right_rot(curr, num)
        if curr == 0:
            zero_count += 1
    return zero_count

def left_rot2(start, n):
    count = 0
    new_num = start - n
    while new_num < 0:
        temp = new_num
        new_num = new_num + 100
        # if start at 0 any number would be < 100 so prevent invalid
        if start == 0 and temp > -100:
            break
        count += 1
    # count any landing on 0 and prevent duplicates
    if new_num == 0 and start != 0:
        count += 1
    return new_num, count

def right_rot2(start, n):
    count = 0
    new_num = start + n
    while new_num > 99:
        new_num = new_num - 100
        count += 1
    # no need to handle land on 0 since crossing into 0 would put it over 99
    return new_num, count

def part_two():
    curr = 50
    zero_count = 0
    for line in lines:
        num = int(line[1:])
        if line[0] == "L":
            curr, temp_count = left_rot2(curr, num)
        else:
            curr, temp_count = right_rot2(curr, num)
        zero_count += temp_count
        temp_count = 0
    return zero_count

lines = parse_input_to_lines("input.txt")
print(part_one())
print(part_two())


