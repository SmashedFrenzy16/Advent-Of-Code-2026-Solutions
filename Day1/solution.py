num_arr = []
num_dict = {}
not_repeated_nums = []
with open("input.txt") as file:

    inp = file.read().splitlines()

    for num in inp:

        num_arr.append(int(num))

    for num in num_arr:

        if num not in not_repeated_nums:

            not_repeated_nums.append(num)

    for num in not_repeated_nums:

        num_dict[num] = num_arr.count(num)

    num_dict_least_common = {k: v for k, v in sorted(num_dict.items(), key = lambda item: item[1])}
    num_dict_most_common = {k: v for k, v in sorted(num_dict.items(), key = lambda item: item[1], reverse=True)}

    print(list(num_dict_most_common)[0] * list(num_dict_most_common)[1] * list(num_dict_most_common)[2])

    print(list(num_dict_least_common)[0] * list(num_dict_least_common)[1] * list(num_dict_least_common)[2])