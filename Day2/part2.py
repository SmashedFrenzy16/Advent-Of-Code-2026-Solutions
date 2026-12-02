colors = ["r", "o", "y", "g", "b", "v"]
inp_arr = []
sorted_inp_arr = []
distance = 0
with open("input.txt") as file:

    inp = file.read()

    for char in inp:

        inp_arr.append(char)

    for i in range(len(inp_arr)):

        if inp_arr[i] == "r":
            sorted_inp_arr.append(inp_arr[i])

    for i in range(len(inp_arr)):
        
                if inp_arr[i] == "v":
                    sorted_inp_arr.append(inp_arr[i])

    for i in range(len(inp_arr)):
        
                if inp_arr[i] == "b":
                    sorted_inp_arr.append(inp_arr[i])

    for i in range(len(inp_arr)):
    
            if inp_arr[i] == "g":
                sorted_inp_arr.append(inp_arr[i])

    for i in range(len(inp_arr)):
        
                if inp_arr[i] == "y":
                    sorted_inp_arr.append(inp_arr[i])

    for i in range(len(inp_arr)):
    
            if inp_arr[i] == "o":
                sorted_inp_arr.append(inp_arr[i])

    current_pos = 0
    current_color = colors[current_pos]

    for char in sorted_inp_arr:
        
        for i in range(len(colors)):

            if colors[i] == char:

                new_pos = i
                new_color = colors[new_pos]

        if new_pos < current_pos:
            distance += (len(colors) - current_pos) + new_pos
        elif current_pos == new_pos:
            distance += 6
        else:
            distance += (new_pos - current_pos)

        current_pos = new_pos
        current_color = new_color

    print(distance)
        