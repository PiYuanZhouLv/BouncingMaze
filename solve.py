import util
import visualize

def discover_fore_tree(wallLR, wallUD, step, x=0, y=0, discoverd=None):
    sub = []
    if discoverd is None:
        discoverd = set()
    x, y = x % len(wallUD[0]), y % len(wallLR)
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        x_, y_, _, _ = util.move(wallLR, wallUD, x, y, dx, dy, step[y][x])
        if (x_, y_) == (x, y):
            continue
        if (x_, y_) in discoverd:
            sub.append([(x_, y_), []])
        else:
            sub.append([(x_, y_), discover_fore_tree(wallLR, wallUD, step, x_, y_, discoverd|{(x, y)})])
    return [(x, y), sub]

def discover_back_tree(wallLR, wallUD, step, x=0, y=0, discoverd=None):
    if discoverd is None:
        discoverd = set()
    sub = []
    x, y = x % len(wallUD[0]), y % len(wallLR)
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        for s in range(1, 10):
            ter = util.move(wallLR, wallUD, x, y, dx, dy, s, True)
            if ter is None:
                continue
            x_, y_, _, _ = ter
            if (x_, y_) == (x, y) or step[y_][x_]!= s:
                continue
            if (x_, y_) in discoverd:
                sub.append([(x_, y_), []])
            else:
                sub.append([(x_, y_), discover_back_tree(wallLR, wallUD, step, x_, y_, discoverd|{(x, y)})])
    return [(x, y), sub]

def find_all_path_between(wallLR, wallUD, step, sx, sy, tx, ty, limit=-1):
    stack = [((sx, sy), ((sx, sy),))]
    answers = []
    try:
        while stack:
            (x, y), path = stack.pop(0)
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                terX, terY, _, _ = util.move(wallLR, wallUD, x, y, dx, dy, step[y][x])
                if (terX, terY) in path:
                    continue
                if (terX, terY) == (tx, ty):
                    answers.append(path + ((tx, ty),))
                    if limit > 0 and len(answers) >= limit:
                        return answers
                    continue
                if ((terX, terY), path + ((terX, terY),)) in stack:
                    continue
                stack.append(((terX, terY), path + ((terX, terY),)))
    except KeyboardInterrupt:
        pass
    return answers

def find_all_answers(wallLR, wallUD, step, limit=-1):
    return find_all_path_between(wallLR, wallUD, step, 0, 0, len(wallUD[0])-1, len(wallLR)-1, limit=limit)

def spread(wallLR, wallUD, step, x, y):
    x, y = x % len(wallUD[0]), y % len(wallLR)
    visited = set()
    waiting = [(x, y)]
    while waiting:
        x, y = pos = waiting.pop(0)
        visited.add(pos)
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            x_, y_, _, _ = util.move(wallLR, wallUD, x, y, dx, dy, step[y][x])
            if (x_, y_) in visited or (x_, y_) in waiting:
                continue
            else:
                waiting.append((x_, y_))
    return visited

def spread_reverse(wallLR, wallUD, step, x, y):
    x, y = x % len(wallUD[0]), y % len(wallLR)
    visited = set()
    waiting = [(x, y)]
    while waiting:
        x, y = pos = waiting.pop(0)
        visited.add(pos)
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            for s in range(1, 10):
                ters = util.move(wallLR, wallUD, x, y, dx, dy, s, True)
                if not ters:
                    continue
                for ter in ters:
                    x_, y_, _, _ = ter
                    if (x_, y_) in visited or (x_, y_) in waiting or step[y_][x_] != s:
                        continue
                    else:
                        waiting.append((x_, y_))
    return visited

if __name__ == '__main__':
    wallLR, wallUD, steps = util.load('question.json')
    n = len(wallUD[0])
    # fore_tree = discover_fore_tree(wallLR, wallUD, steps)
    # back_tree = discover_back_tree(wallLR, wallUD, steps)
    fore = spread(wallLR, wallUD, steps, 0, 0)
    back = spread_reverse(wallLR, wallUD, steps, -1, -1)
    answers = find_all_answers(wallLR, wallUD, steps, limit=100)

    # print('fore tree:', fore_tree)
    # print('back tree:', back_tree)
    for i, answer in enumerate(answers):
        print(i+1, ':', answer)

    base = visualize.draw_base(n, wallLR, wallUD, steps, False, False)

    # visualize.draw_tree(base, fore_tree, 'blue')
    # visualize.draw_tree(base, back_tree, 'pink')
    visualize.draw_answer(base, answers[-1], 'red')
    # visualize.dye_area(base, fore_tree, 'blue', -3)
    visualize.dye_area(base, fore, 'blue', -3)
    # visualize.dye_area(base, back_tree, 'pink', 3)
    visualize.dye_area(base, back, 'pink', 3)
    visualize.dye_area(base, answers[-1], 'red', 0)

    base.save('discover.png')
    base.show()
