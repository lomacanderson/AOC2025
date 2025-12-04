def parse_input_to_lines(fname):
    with open(fname, "r") as file:
        return [line.rstrip() for line in file]

def part_one(input_list):
    sum = 0
    for line in input_list:
        first_num = 0
        second_num = 0
        for i in range (len(line)):
            if int(line[i]) > int(first_num):
                # not enough space to make first num
                if i == len(line) - 1:
                    second_num = line[i]
                else:
                    first_num = line[i]
                    second_num = line[i + 1]
                # not big enough for first num but bigger than second
            elif int(line[i]) > int(second_num):
                second_num = line[i]
        # note this is string addition
        sum += int(first_num + second_num)
    return sum

def part_two(input_list):
    sum = 0
    for line in input_list:
        # gets populated with selected numbers
        string_num = ""
        start_index = -1
        for i in range(12):
            temp_high = 0
            # limit selections to after previous index but not too little space
            for j in range ((len(line) - 12 + i), start_index, -1):
                if int(line[j]) >= temp_high:
                    temp_high = int(line[j])
                    start_index = j
            string_num += str(temp_high)
        sum += int(string_num)
    return sum



lines = parse_input_to_lines("input.txt")
print(part_one(lines))
print(part_two(lines))