import json


def move(wallLR, wallUD, x, y, dx, dy, s, reverse=False):
    sc = 0
    ret = []
    for _ in range(s):
        sc += 1
        if dx:
            if wallLR[y][x+(dx>0)]&{(1, False): 0b0001, (-1, False): 0b0010, (1, True): 0b0010, (-1, True): 0b0001}[(dx, reverse)]:
                if reverse and wallLR[y][x+(-dx>0)]&{1: 0b0010, -1: 0b0001}[-dx] and not wallLR[y][x+(dx>0)]&{1: 0b0001, -1: 0b0010}[dx]:
                    rs = move(wallLR, wallUD, x-dx, y, -dx, dy, s-sc, reverse)
                    if rs:
                        for r in rs:
                            ret.append(r)
                    if not wallLR[y][x+(-dx>0)]&{1: 0b0001, -1: 0b0010}[-dx]:
                        for sl in range(0, s-sc):
                            rs = move(wallLR, wallUD, x+dx, y, dx, dy, sl, reverse) or []
                            for r in rs:
                                ret.append(r)
                elif reverse and wallLR[y][x+(-dx>0)]&{1:0b1000, -1:0b0100}[dx]:
                    rs = move(wallLR, wallUD, x, y, dx, dy, s-sc, reverse)
                    if rs:
                        for r in rs:
                            ret.append(r)
                elif reverse and not wallLR[y][x+(-dx>0)]&{1:0b0001, -1:0b0010}[-dx] and not wallLR[y][x+(dx>0)]&{1: 0b0001, -1: 0b0010}[dx]:
                    for sl in range(0, s-sc):
                        rs = move(wallLR, wallUD, x+dx, y, dx, dy, sl, reverse) or []
                        for r in rs:
                            ret.append(r)
                x += dx
            elif wallLR[y][x+(dx>0)]&{(1, False): 0b0100, (-1, False): 0b1000, (1, True): 0b0100, (-1, True): 0b1000}[(dx, reverse)]:
                if reverse:
                    # return None
                    break
                else:
                    # return x, y, dx, dy
                    ret.append((x, y, dx, dy))
                    break
            else:
                if reverse and wallLR[y][x+(dx>0)]&{1:0b0001, -1:0b0010}[dx]:
                    break
                if wallLR[y][x+(-dx>0)]&{(1, False): 0b0001, (-1, False): 0b0010, (1, True): 0b0010, (-1, True): 0b0001}[(-dx, reverse)]:
                    dx *= -1
                    x += dx
                else:
                    # return x, y, 0, dy
                    ret.append((x, y, 0, dy))
                    break
        else:
            if wallUD[y+(dy>0)][x]&{(1, False): 0b0001, (-1, False): 0b0010, (1, True): 0b0010, (-1, True): 0b0001}[(dy, reverse)]:
                if reverse and wallUD[y+(-dy>0)][x]&{(1, False): 0b0001, (-1, False): 0b0010, (1, True): 0b0010, (-1, True): 0b0001}[(-dy, reverse)] and not wallUD[y+(dy>0)][x]&{1: 0b0001, -1: 0b0010}[dy]:
                    rs = move(wallLR, wallUD, x, y-dy, dx, -dy, s-sc, reverse)
                    if rs:
                        for r in rs:
                            ret.append(r)
                    if not wallUD[y+(-dy>0)][x]&{1: 0b0001, -1: 0b0010}[-dy]:
                        for sl in range(0, s-sc):
                            rs = move(wallLR, wallUD, x, y+dy, dx, dy, sl, reverse) or []
                            for r in rs:
                                ret.append(r)
                elif reverse and wallUD[y+(-dy>0)][x]&{1:0b1000, -1:0b0100}[dy]:
                    rs = move(wallLR, wallUD, x, y, dx, dy, s-sc, reverse)
                    if rs:
                        for r in rs:
                            ret.append(r)
                elif reverse and not wallUD[y+(-dy>0)][x]&{1:0b0001, -1:0b0010}[-dy] and not wallUD[y+(dy>0)][x]&{1: 0b0001, -1: 0b0010}[dy]:
                    for sl in range(0, s-sc):
                        rs = move(wallLR, wallUD, x, y+dy, dx, dy, sl, reverse) or []
                        for r in rs:
                            ret.append(r)
                y += dy
            elif wallUD[y+(dy>0)][x]&{(1, False): 0b0100, (-1, False): 0b1000, (1, True): 0b0100, (-1, True): 0b1000}[(dy, reverse)]:
                if reverse:
                    # return None
                    break
                else:
                    # return x, y, dx, dy
                    ret.append((x, y, dx, dy))
                    break
            else:
                if reverse and wallUD[y+(dy>0)][x]&{1:0b0001, -1:0b0010}[dy]:
                    break
                if wallUD[y+(-dy>0)][x]&{(1, False): 0b0001, (-1, False): 0b0010, (1, True): 0b0010, (-1, True): 0b0001}[(-dy, reverse)]:
                    dy *= -1
                    y += dy
                else:
                    # return x, y, dx, 0
                    ret.append((x, y, dx, 0))
                    break
    else:
        ret.append((x, y, dx, dy))
    if not ret:
        return None
    return ret if reverse else ret[0]
    # return x, y, dx, dy

def save(wallLR, wallUD, steps, filename):
    with open(filename, 'w') as f:
        json.dump({
            'wallLR': wallLR,
            'wallUD': wallUD,
            'steps': steps
        }, f)

def load(filename):
    with open(filename, 'r') as f:
        data = json.load(f)
    return data['wallLR'], data['wallUD'], data['steps']

def save_3d(wallLR, wallUD, ladder, steps, filename):
    with open(filename, 'w') as f:
        json.dump({
            'wallLR': wallLR,
            'wallUD': wallUD,
            'ladder': ladder,
            'steps': steps
        }, f)

def load_3d(filename):
    with open(filename, 'r') as f:
        data = json.load(f)
    return data['wallLR'], data['wallUD'], data['ladder'], data['steps']

def reverse_partition(s: str, sep: str):
    return tuple(map(lambda x: x[::-1], s[::-1].partition(sep[::-1])))[::-1]

def save_5d_imgs(imgs, name):
    for i, img in enumerate(imgs):
        nl, sep, nr = reverse_partition(name, '.')
        img.save(f'{nl}-{i}{sep}{nr}')