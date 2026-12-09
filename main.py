import os


def bfs(g, s, e, w):
    g[s] = 35
    q = [s]
    ap = q.append
    h = 0
    dist = 0
    end = 1
    while h < len(q):
        if h == end:
            dist += 1
            end = len(q)
        cur = q[h]
        h += 1
        nd = dist + 1
        nb = cur - w
        if g[nb] != 35:
            if nb == e:
                return nd
            g[nb] = 35
            ap(nb)
        nb = cur + w
        if g[nb] != 35:
            if nb == e:
                return nd
            g[nb] = 35
            ap(nb)
        nb = cur - 1
        if g[nb] != 35:
            if nb == e:
                return nd
            g[nb] = 35
            ap(nb)
        nb = cur + 1
        if g[nb] != 35:
            if nb == e:
                return nd
            g[nb] = 35
            ap(nb)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    toks = data.split()
    t = int(toks[0])
    p = 1
    out = []
    for _ in range(t):
        r = int(toks[p])
        c = int(toks[p + 1])
        p += 2
        w = c + 2
        g = bytearray(b"#" * ((r + 2) * w))
        for i in range(r):
            row = toks[p]
            p += 1
            base = (i + 1) * w + 1
            g[base:base + c] = row
        s = g.find(83)
        e = g.find(69)
        out.append(str(bfs(g, s, e, w)))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
