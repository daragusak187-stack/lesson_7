def Puh():

    data = list(map(int, input().split()))
    N = data[0]
    n = data[1]
    diameter = data[2:]

    suitable_indices = [i + 1 for i, d in enumerate(diameter) if d > n]

    if suitable_indices:
        print(f"1 {suitable_indices[0]} {len(suitable_indices)}")
    else:
        print("0")

Puh()