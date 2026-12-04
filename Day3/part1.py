count = 0
with open("input.txt") as file:

    forest_arr = file.read().strip().splitlines()

    for i in range(len(forest_arr)):

        for j in range(len(forest_arr[i])):

            if forest_arr[i][j] == "#":

                for k in range(1, len(forest_arr)):

                    try:

                        if forest_arr[i][j] == "#" and forest_arr[i + k][j] == "#" and forest_arr[i][j + k] == "#" and forest_arr[i + k][j + k] == "#":

                            count += 1
                    except:
                        print("Not valid")

    print(count)



                

        

    

