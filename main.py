import os


def solve(data):
    # The header alone settles two shapes: a lone vertex, and fewer
    # edges than any spanning tree needs.
    head = data.split(b"\n", 1)[0].split()
    n = int(head[0])
    if n == 1:
        return 0
    if int(head[1]) < n - 1:
        return -1

    nums = list(map(int, data.split()))
    # Pack each edge into one integer, weight in the high bits and the
    # two endpoints (each under 2**16) below it, so sorting the list
    # orders edges by weight with plain integer comparisons.
    edges = [
        (w << 32) | (u << 16) | v
        for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
    ]
    edges.sort()

    # Union-find in one list: a root holds the negated size of its
    # tree, every other vertex holds its parent. Joining by size
    # keeps every climb at most log2(n) steps, so no path
    # compression is needed.
    parent = [-1] * n
    total = 0
    taken = 0
    need = n - 1

    for e in edges:
        ru = (e >> 16) & 65535
        while parent[ru] >= 0:
            ru = parent[ru]
        rv = e & 65535
        while parent[rv] >= 0:
            rv = parent[rv]
        if ru == rv:
            continue
        # Attach the smaller tree under the larger one.
        if parent[ru] > parent[rv]:
            ru, rv = rv, ru
        parent[ru] += parent[rv]
        parent[rv] = ru
        total += e >> 32
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
