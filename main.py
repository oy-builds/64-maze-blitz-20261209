import os

# Translate table: '#' -> 1 (blocked), every other byte -> 0 (open).
_TRANS = bytes(1 if i == 35 else 0 for i in range(256))


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    i = 1
    out = []
    ap = out.append
    for _ in range(t):
        line = lines[i]
        i += 1
        sp = line.find(b' ')
        R = int(line[:sp])
        C = int(line[sp + 1:])
        # Flat grid padded with walls; stride W. Rows copied in C.
        W = C + 2
        n = (R + 2) * W
        grid = bytearray(b'#' * n)
        start = end = -1
        base = W + 1
        for r in range(R):
            row = lines[i]
            i += 1
            o = base + r * W
            grid[o:o + C] = row
            s = row.find(b'S')
            if s >= 0:
                start = o + s
            e = row.find(b'E')
            if e >= 0:
                end = o + e
        # Walls pre-marked as visited: one check per neighbour.
        blocked = grid.translate(_TRANS)
        blocked[start] = 1
        q = [start]
        qa = q.append
        head = 0
        qlen = 1
        dist = 0
        ans = -1
        while head < qlen:
            layer_end = qlen
            dist += 1
            while head < layer_end:
                idx = q[head]
                head += 1
                if idx == end:
                    ans = dist - 1
                    head = qlen
                    break
                up = idx - W
                if not blocked[up]:
                    blocked[up] = 1
                    qa(up)
                    qlen += 1
                dn = idx + W
                if not blocked[dn]:
                    blocked[dn] = 1
                    qa(dn)
                    qlen += 1
                lf = idx - 1
                if not blocked[lf]:
                    blocked[lf] = 1
                    qa(lf)
                    qlen += 1
                rt = idx + 1
                if not blocked[rt]:
                    blocked[rt] = 1
                    qa(rt)
                    qlen += 1
        ap(str(ans))
    out_id = name[:-3] if name.endswith('.in') else name
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + out_id + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


main()
