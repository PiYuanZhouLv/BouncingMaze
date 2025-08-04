import random
import time
import util
import weakref

def random_map(n, r, s, v):
    wallLR = [[0 if c in (0, n) else 3 for c in range(n+1)] for _ in range(n)]
    wallUD = [[0 if r in (0, n) else 3 for _ in range(n)] for r in range(n+1)]

    for _ in range(int((n*(n-1)*r)**s/(1-v))):
        if random.random() > 1 - v:
            continue
        wall_type = random.choice([0b0000, 0b0000, 0b1000, 0b0100, 0b0010, 0b0001])
        wall_length = (n*(n-1)*r)**(1-s)*(random.random()+0.5)
        wall_x = random.randint(1, n-1)
        wall_y = random.random()*n
        wall_s = min(n-1, max(0, round(wall_y-wall_length/2)))
        wall_e = min(n-1, max(0, round(wall_y+wall_length/2)-1))
        if wall_s > wall_e:
            if random.random() >= 0.5:
                wall_s = wall_e
            else:
                wall_e = wall_s
        for y in range(wall_s, wall_e+1):
            wallLR[y][wall_x] = wall_type
    
    for _ in range(int((n*(n-1)*r)**s/(1-v))):
        if random.random() > 1 - v:
            continue
        wall_type = random.choice([0b0000, 0b0000, 0b1000, 0b0100, 0b0010, 0b0001])
        wall_length = (n*(n-1)*r)**(1-s)*(random.random()+0.5)
        wall_x = random.randint(1, n-1)
        wall_y = random.random()*n
        wall_s = min(n-1, max(0, round(wall_y-wall_length/2)))
        wall_e = min(n-1, max(0, round(wall_y+wall_length/2)-1))
        if wall_s > wall_e:
            if random.random() >= 0.5:
                wall_s = wall_e
            else:
                wall_e = wall_s
        for y in range(wall_s, wall_e+1):
            wallUD[wall_x][y] = wall_type
    
    return wallLR, wallUD

def fill_number(n, wallLR, wallUD, debug='disable'):
    class WeakableList(list): pass
    class Node:
        def __init__(self, x, y, wallLR, wallUD) -> None:
            self.in_fore_tree = False
            self.in_back_tree = False
            self.fore_parent = None
            self.back_parent = None
            self.fore_cannot_spread_in_stage1 = False
            self.back_cannot_summon_here_at_stage1 = False
            self.back_cannot_spread_in_stage1 = False
            self.back_cannot_spread_in_stage2 = False
            self.number = None
            self.x = x
            self.y = y
            self.wallLR = wallLR
            self.wallUD = wallUD
            self.fore_children = []  # List to track children in the fore tree
            self.back_children = []  # List to track children in the back tree
        
        def set_reference_table(self, reference):
            self.reference_table = weakref.ref(reference)
        
        def spread_fore(self, stage=1):
            can_spread_to = self.enum_fore(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            self.number = ter
            ret = 'success'
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, ter)
                if (terX, terY) == (self.x, self.y):
                    continue
                child_node = self.reference_table()[terY][terX]
                if not child_node.in_fore_tree:
                    child_node.in_fore_tree = True
                    child_node.fore_parent = weakref.ref(self)
                    self.fore_children.append(weakref.ref(child_node))  # Add to fore_children
                if child_node.in_back_tree:
                    self.in_back_tree = True
                    self.back_parent = weakref.ref(child_node)
                    child_node.back_children.append(weakref.ref(self))  # Add to back_children
                    node = child_node
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                        if (terX2, terY2) == (child_node.x, child_node.y):
                            continue
                        child_node2 = self.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(child_node)
                            child_node.fore_children.append(weakref.ref(child_node2))
                    while node.back_parent is not None:
                        node = node.back_parent()
                        node.in_fore_tree = True
                        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                            if (terX2, terY2) == (node.x, node.y):
                                continue
                            child_node2 = self.reference_table()[terY2][terX2]
                            if not child_node2.in_fore_tree:
                                child_node2.in_fore_tree = True
                                child_node2.fore_parent = weakref.ref(node)
                                node.fore_children.append(weakref.ref(child_node2))
                    node = self
                    while node.fore_parent is not None:
                        parent = node
                        node = node.fore_parent()
                        node.back_parent = weakref.ref(parent)
                        parent.back_children.append(weakref.ref(node))  # Add to back_children
                        node.in_back_tree = True
                    ret = 'met'
            return ret
        
        def spread_back(self, stage=1):
            can_spread_to = self.enum_back(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            (terX, terY), s = ter
            # terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, d[0], d[1], s, True)
            child_node = self.reference_table()[terY][terX]
            child_node.in_back_tree = True
            child_node.back_parent = weakref.ref(self)
            child_node.number = s
            self.back_children.append(weakref.ref(child_node))  # Add to back_children
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                self.reference_table()[terY2][terX2].back_cannot_summon_here_at_stage1 = True
            if child_node.in_fore_tree:
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                    if (terX2, terY2) == (child_node.x, child_node.y):
                        continue
                    child_node2 = self.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(child_node)
                        child_node.fore_children.append(weakref.ref(child_node2))
                node = child_node
                while node.fore_parent is not None:
                    parent = node
                    node = node.fore_parent()
                    node.back_parent = weakref.ref(parent)
                    parent.back_children.append(weakref.ref(node))  # Add to back_children
                    node.in_back_tree = True
                node = self
                self.in_fore_tree = True
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                    if (terX2, terY2) == (node.x, node.y):
                        continue
                    child_node2 = self.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(node)
                        node.fore_children.append(weakref.ref(child_node2))
                while node.back_parent is not None:
                    node = node.back_parent()
                    node.in_fore_tree = True
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                        if (terX2, terY2) == (node.x, node.y):
                            continue
                        child_node2 = self.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(node)
                            node.fore_children.append(weakref.ref(child_node2))
                return 'met'
            return 'success'
        
        def enum_fore(self, stage=1):
            result = []
            for s in range(1, 10):
                if stage == 1:
                    back_count = 0
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = (terX, terY) == (self.x, self.y) or not self.reference_table()[terY][terX].in_fore_tree
                        back_count += self.reference_table()[terY][terX].in_back_tree
                        if not condition or back_count >= 2:
                            condition = False
                            break
                    if condition:
                        result.append(s)
                elif stage == 2:
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = not self.reference_table()[terY][terX].in_back_tree
                        if not condition:
                            break
                    if condition:
                        result.append(s)
            return result
        
        def enum_back(self, stage=1):
            result = []
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                for s in range(1, 10):
                    ters = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s, True)
                    if not ters:
                        continue
                    for ter in ters:
                        terX, terY, _, _ = ter
                        if ((terX, terY), s) in result:
                            continue
                        if (self.reference_table()[terY][terX].in_fore_tree and stage == 2) or self.reference_table()[terY][terX].number is not None or (terX, terY) == (self.x, self.y) or (stage == 1 and self.reference_table()[terY][terX].back_cannot_summon_here_at_stage1):
                            continue
                        if stage == 2:
                            result.append(((terX, terY), s))
                        elif stage == 1:
                            for dx2, dy2 in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                                terX2, terY2, _, _ = util.move(self.wallLR, self.wallUD, terX, terY, dx2, dy2, s)
                                condition = (terX2, terY2) == (self.x, self.y) or (not self.reference_table()[terY2][terX2].in_back_tree)
                                if not condition:
                                    break
                            if condition:
                                result.append(((terX, terY), s))
            return result
        
        def __repr__(self):
            return f"Node({self.x}, {self.y}, {self.number}, in_fore_tree={self.in_fore_tree}, in_back_tree={self.in_back_tree})"
    node_map = WeakableList([Node(x, y, wallLR, wallUD) for x in range(n)] for y in range(n))
    for line in node_map:
        for node in line:
            node.set_reference_table(node_map)
    node_map[0][0].in_fore_tree = True
    node_map[-1][-1].in_back_tree = True
    node_map[-1][-1].number = 0
    node_list = []
    for line in node_map:
        node_list.extend(line)
    stage = 1
    double_check = False
    lst_print = 0
    while True:
        fore_cannot_spread = False
        back_cannot_spread = False
        fore_can_spread = [node for node in node_list if node.in_fore_tree and (not node.fore_cannot_spread_in_stage1 if stage == 1 else True) and node.number is None]
        weight = [1/((n-node.x)**0.631+(n-node.y)**0.631)**(1/0.631) for node in fore_can_spread]
        if fore_can_spread:
            result = (chosen := random.choices(fore_can_spread, weight)[0]).spread_fore(stage)
            if debug == 'full':
                print(stage, 'fore:', (chosen.x, chosen.y), result)
                print(*[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in node_map], sep='\n')
            if result == 'met':
                stage = 2
            elif result == 'fail':
                if stage == 1:
                    chosen.fore_cannot_spread_in_stage1 = True
                else:
                    chosen.number = 0
        else:
            fore_cannot_spread = True
        for _ in range(2):
            back_can_spread = [node for node in node_list if node.in_back_tree and (not node.back_cannot_spread_in_stage1 if stage == 1 else not node.back_cannot_spread_in_stage2)]
            weight = [1/((1+node.x)**0.631+(1+node.y)**0.631)**(1/0.631) for node in back_can_spread]
            if back_can_spread:
                result = (chosen := random.choices(back_can_spread, weight)[0]).spread_back(stage)
                if debug == 'full':
                    print(stage, 'back:', (chosen.x, chosen.y), result)
                    print(*[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in node_map], sep='\n')
                if result == 'met':
                    stage = 2
                elif result == 'fail':
                    if stage == 1:
                        chosen.back_cannot_spread_in_stage1 = True
                    else:
                        chosen.back_cannot_spread_in_stage2 = True
            else:
                back_cannot_spread = True
        if debug == 'digest' and time.time() - lst_print >= 3:
            lst_print = time.time()
            total = filled = 0
            for node in node_list:
                total += 1
                if node.number:
                    filled += 1
            print(f'[Stage {stage}] |{"#"*int(filled/total*80):<80}| {filled/total:.2%}')
        if fore_cannot_spread and back_cannot_spread:
            if not double_check:
                double_check = True
            else:
                if stage == 1:
                    return None
                else:
                    isolated = []
                    isolated_nodes = [node for node in node_list if node.number is None]
                    for node in isolated_nodes:
                        node.number = random.randint(1, 9)
                        isolated.append((node.x, node.y))
                    answer = []
                    node = node_map[0][0]
                    while node != node_map[-1][-1]:
                        answer.append((node.x, node.y))
                        if node.back_parent is not None:
                            node = node.back_parent()
                        else:
                            node = next(filter(lambda n: n().in_back_tree, node.fore_children))()
                    answer.append((node.x, node.y))
                    def walk_tree(node, visited, mode='fore'):
                        ret = []
                        if mode == 'fore':
                            for sub in node.fore_children:
                                child = sub()
                                if (child.x, child.y) in visited:
                                    ret.append([(child.x, child.y), ()])
                                else:
                                    ret.append(walk_tree(child, visited|{(node.x, node.y)}, 'fore'))
                            return [(node.x, node.y), ret]
                        else:
                            for sub in node.back_children:
                                child = sub()
                                if (child.x, child.y) in visited:
                                    ret.append([(child.x, child.y), ()])
                                else:
                                    ret.append(walk_tree(child, visited|{(node.x, node.y)}, 'back'))
                            return [(node.x, node.y), ret]
                    fore_tree = walk_tree(node_map[0][0], set(), 'fore')
                    back_tree = walk_tree(node_map[-1][-1], set(), 'back')
                    steps = [[node.number for node in line] for line in node_map]
                    return steps, answer, fore_tree, back_tree, isolated
        else:
            double_check = False

def random_map_3d(n, l, r, s, v, p):
    wallLR, wallUD = tuple(zip(*[random_map(n, r, s, v) for _ in range(l)]))
    ladder = [[[random.random()<=p for _ in range(n)] for _ in range(n)] for _ in range(l-1)]
    ladder[0][0][0] = ladder[-1][-1][-1] = False
    return wallLR, wallUD, ladder

def fill_number_3d_with_magic_port(n, l, wallLR, wallUD, ladder, magic, debug='disable'):
    # def spread_up_and_down(source_node, mode):
    #     if mode == 'fore':
    #         node = source_node
    #         while node.up:
    #             parent = node
    #             node = node.up()
    #             if not node.in_fore_tree:
    #                 parent.fore_children.append(weakref.ref(node))
    #                 node.fore_parent = weakref.ref(parent)
    #                 node.in_fore_tree = True
    #         node = source_node
    #         while node.down:
    #             parent = node
    #             node = node.down()
    #             if not node.in_fore_tree:
    #                 parent.fore_children.append(weakref.ref(node))
    #                 node.fore_parent = weakref.ref(parent)
    #                 node.in_fore_tree = True
    #     elif mode == 'back':
    #         node = source_node
    #         while node.up:
    #             parent = node
    #             node = node.up()
    #             if not node.in_back_tree:
    #                 parent.back_children.append(weakref.ref(node))
    #                 node.back_parent = weakref.ref(parent)
    #                 node.in_back_tree = True
    #         node = source_node
    #         while node.down:
    #             parent = node
    #             node = node.down()
    #             if not node.in_back_tree:
    #                 parent.back_children.append(weakref.ref(node))
    #                 node.back_parent = weakref.ref(parent)
    #                 node.in_back_tree = True
    def spread_connected(source_node, mode):
        need_spread = []
        if mode == 'fore':
            for node in source_node.connected:
                node = node()
                if not node.in_fore_tree:
                    source_node.fore_children.append(weakref.ref(node))
                    node.fore_parent = weakref.ref(source_node)
                    node.in_fore_tree = True
                    need_spread.append(node)
        elif mode == 'back':
            for node in source_node.connected:
                node = node()
                if not node.in_back_tree:
                    source_node.back_children.append(weakref.ref(node))
                    node.back_parent = weakref.ref(source_node)
                    node.in_back_tree = True
                    need_spread.append(node)
        for node in need_spread:
            spread_connected(node, mode)
    class WeakableList(list): pass
    class Node:
        def __init__(self, x, y, z, wallLR, wallUD) -> None:
            self.in_fore_tree = False
            self.in_back_tree = False
            self.fore_parent = None
            self.back_parent = None
            self.fore_cannot_spread_in_stage1 = False
            self.back_cannot_summon_here_at_stage1 = False
            self.back_cannot_spread_in_stage1 = False
            self.back_cannot_spread_in_stage2 = False
            self.number = None
            self.x = x
            self.y = y
            self.z = z
            # self.up = self.down = None
            self.connected = []
            self.wallLR = wallLR
            self.wallUD = wallUD
            self.fore_children = []  # List to track children in the fore tree
            self.back_children = []  # List to track children in the back tree
        
        def set_reference_table(self, reference):
            self.reference_table = weakref.ref(reference)
        
        def spread_fore(self, stage=1):
            can_spread_to = self.enum_fore(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            self.number = ter
            ret = 'success'
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, ter)
                if (terX, terY) == (self.x, self.y):
                    continue
                child_node = self.reference_table()[terY][terX]
                if not child_node.in_fore_tree:
                    child_node.in_fore_tree = True
                    child_node.fore_parent = weakref.ref(self)
                    self.fore_children.append(weakref.ref(child_node))  # Add to fore_children
                    spread_connected(child_node, 'fore')
                if child_node.in_back_tree:
                    self.in_back_tree = True
                    self.back_parent = weakref.ref(child_node)
                    child_node.back_children.append(weakref.ref(self))  # Add to back_children
                    node = child_node
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if not child_node.number:
                            continue
                        terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                        if (terX2, terY2) == (child_node.x, child_node.y):
                            continue
                        child_node2 = child_node.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(child_node)
                            child_node.fore_children.append(weakref.ref(child_node2))
                            spread_connected(child_node2, mode='fore')
                    while node.back_parent is not None:
                        node = node.back_parent()
                        node.in_fore_tree = True
                        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            if not node.number:
                                continue
                            terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                            if (terX2, terY2) == (node.x, node.y):
                                continue
                            child_node2 = node.reference_table()[terY2][terX2]
                            if not child_node2.in_fore_tree:
                                child_node2.in_fore_tree = True
                                child_node2.fore_parent = weakref.ref(node)
                                node.fore_children.append(weakref.ref(child_node2))
                                spread_connected(child_node2, 'fore')
                    node = self
                    while node.fore_parent is not None:
                        parent = node
                        node = node.fore_parent()
                        node.back_parent = weakref.ref(parent)
                        parent.back_children.append(weakref.ref(node))  # Add to back_children
                        node.in_back_tree = True
                        spread_connected(node, 'back')
                    ret = 'met'
            return ret
        
        def spread_back(self, stage=1):
            can_spread_to = self.enum_back(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            (terX, terY), s = ter
            # terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, d[0], d[1], s, True)
            child_node = self.reference_table()[terY][terX]
            child_node.in_back_tree = True
            child_node.back_parent = weakref.ref(self)
            child_node.number = s
            self.back_children.append(weakref.ref(child_node))  # Add to back_children
            spread_connected(child_node, 'back')
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                self.reference_table()[terY2][terX2].back_cannot_summon_here_at_stage1 = True
            if child_node.in_fore_tree:
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                    if (terX2, terY2) == (child_node.x, child_node.y):
                        continue
                    child_node2 = child_node.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(child_node)
                        child_node.fore_children.append(weakref.ref(child_node2))
                        spread_connected(child_node2, 'fore')
                node = child_node
                while node.fore_parent is not None:
                    parent = node
                    node = node.fore_parent()
                    node.back_parent = weakref.ref(parent)
                    parent.back_children.append(weakref.ref(node))  # Add to back_children
                    node.in_back_tree = True
                    spread_connected(node, 'back')
                node = self
                self.in_fore_tree = True
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    if not node.number:
                        continue
                    terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                    if (terX2, terY2) == (node.x, node.y):
                        continue
                    child_node2 = node.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(node)
                        node.fore_children.append(weakref.ref(child_node2))
                        spread_connected(child_node2, 'fore')
                while node.back_parent is not None:
                    node = node.back_parent()
                    node.in_fore_tree = True
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if not node.number:
                            continue
                        terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                        if (terX2, terY2) == (node.x, node.y):
                            continue
                        child_node2 = node.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(node)
                            node.fore_children.append(weakref.ref(child_node2))
                            spread_connected(child_node2, 'fore')
                return 'met'
            return 'success'
        
        def enum_fore(self, stage=1):
            result = []
            for s in range(1, 10):
                if stage == 1:
                    back_count = 0
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = (terX, terY) == (self.x, self.y) or not self.reference_table()[terY][terX].in_fore_tree
                        back_count += self.reference_table()[terY][terX].in_back_tree
                        if not condition or back_count >= 2:
                            condition = False
                            break
                    if condition:
                        result.append(s)
                elif stage == 2:
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = not self.reference_table()[terY][terX].in_back_tree
                        if not condition:
                            break
                    if condition:
                        result.append(s)
            return result
        
        def enum_back(self, stage=1):
            result = []
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                for s in range(1, 10):
                    ters = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s, True)
                    if not ters:
                        continue
                    for ter in ters:
                        terX, terY, _, _ = ter
                        if ((terX, terY), s) in result:
                            continue
                        if (self.reference_table()[terY][terX].in_fore_tree and stage == 2) or self.reference_table()[terY][terX].number is not None or (terX, terY) == (self.x, self.y) or (stage == 1 and self.reference_table()[terY][terX].back_cannot_summon_here_at_stage1):
                            continue
                        if stage == 2:
                            result.append(((terX, terY), s))
                        elif stage == 1:
                            for dx2, dy2 in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                                terX2, terY2, _, _ = util.move(self.wallLR, self.wallUD, terX, terY, dx2, dy2, s)
                                condition = (terX2, terY2) == (self.x, self.y) or (not self.reference_table()[terY2][terX2].in_back_tree)
                                if not condition:
                                    break
                            if condition:
                                result.append(((terX, terY), s))
            return result
        
        def __repr__(self):
            return f"Node({self.x}, {self.y}, {self.z}, {self.number}, in_fore_tree={self.in_fore_tree}, in_back_tree={self.in_back_tree})"
    node_map = [WeakableList([Node(x, y, z, wallLR[z], wallUD[z]) for x in range(n)] for y in range(n)) for z in range(l)]
    for plane in node_map:
        for line in plane:
            for node in line:
                node.set_reference_table(plane)
    for z, interplane in enumerate(ladder):
        for y, line in enumerate(interplane):
            for x, connected in enumerate(line):
                if connected:
                    node_map[z][y][x].connected.append(weakref.ref(node_map[z+1][y][x]))
                    node_map[z+1][y][x].connected.append(weakref.ref(node_map[z][y][x]))
    for ports in magic.values():
        for p1 in ports:
            for p2 in ports:
                if p1 == p2:
                    continue
                node_map[p1[2]][p1[1]][p1[0]].connected.append(weakref.ref(node_map[p2[2]][p2[1]][p2[0]]))
    node_map[0][0][0].in_fore_tree = True
    node_map[-1][-1][-1].in_back_tree = True
    node_map[-1][-1][-1].number = 0
    node_list = []
    for plane in node_map:
        for line in plane:
            node_list.extend(line)
    stage = 1
    double_check = False
    lst_print = 0
    while True:
        fore_cannot_spread = False
        back_cannot_spread = False
        fore_can_spread = [node for node in node_list if node.in_fore_tree and (not node.fore_cannot_spread_in_stage1 if stage == 1 else True) and node.number is None]
        # weight = [1/((n-node.x)**0.631+(n-node.y)**0.631)**(1/0.631) for node in fore_can_spread]
        weight = [1/((n-node.x)**0.631+(n-node.y)**0.631+3*(l-node.z)**0.631)**(1/0.631) for node in fore_can_spread]
        if fore_can_spread:
            result = (chosen := random.choices(fore_can_spread, weight)[0]).spread_fore(stage)
            if debug == 'full':
                print(stage, 'fore:', (chosen.x, chosen.y, chosen.z), result)
                for z, plane in enumerate(node_map):
                    print(z, *[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in plane], sep='\n')
            if result == 'met':
                stage = 2
            elif result == 'fail':
                if stage == 1:
                    chosen.fore_cannot_spread_in_stage1 = True
                else:
                    chosen.number = 0
        else:
            fore_cannot_spread = True
        for _ in range(2):
            back_can_spread = [node for node in node_list if node.in_back_tree and (not node.back_cannot_spread_in_stage1 if stage == 1 else not node.back_cannot_spread_in_stage2)]
            # weight = [1/((1+node.x)**0.631+(1+node.y)**0.631)**(1/0.631) for node in back_can_spread]
            weight = [1/((1+node.x)**0.631+(1+node.y)**0.631+3*(1+node.z)**0.631)**(1/0.631) for node in back_can_spread]
            if back_can_spread:
                result = (chosen := random.choices(back_can_spread, weight)[0]).spread_back(stage)
                if debug == 'full':
                    print(stage, 'back:', (chosen.x, chosen.y, chosen.z), result)
                    for z, plane in enumerate(node_map):
                        print(z, *[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in plane], sep='\n')
                if result == 'met':
                    stage = 2
                elif result == 'fail':
                    if stage == 1:
                        chosen.back_cannot_spread_in_stage1 = True
                    else:
                        chosen.back_cannot_spread_in_stage2 = True
            else:
                back_cannot_spread = True
        if debug == 'digest' and time.time() - lst_print >= 3:
            lst_print = time.time()
            total = filled = 0
            for node in node_list:
                total += 1
                if node.number:
                    filled += 1
            print(f'[Stage {stage}] |{"#"*int(filled/total*80):<80}| {filled/total:.2%}')
        if fore_cannot_spread and back_cannot_spread:
            if not double_check:
                double_check = True
            else:
                if stage == 1:
                    return None
                else:
                    isolated = []
                    isolated_nodes = [node for node in node_list if node.number is None]
                    for node in isolated_nodes:
                        node.number = random.randint(1, 9)
                        isolated.append((node.x, node.y, node.z))
                    answer = []
                    node = node_map[0][0][0]
                    while node != node_map[-1][-1][-1]:
                        answer.append((node.x, node.y, node.z))
                        if node.back_parent is not None:
                            node = node.back_parent()
                        else:
                            node = next(filter(lambda n: n().in_back_tree, node.fore_children))()
                    answer.append((node.x, node.y, node.z))
                    def walk_tree(node, visited, mode='fore'):
                        ret = []
                        if mode == 'fore':
                            for sub in node.fore_children:
                                child = sub()
                                if (child.x, child.y, child.z) in visited:
                                    ret.append([(child.x, child.y, child.z), ()])
                                else:
                                    visited.add((node.x, node.y, node.z))
                                    ret.append(walk_tree(child, visited, 'fore'))
                            return [(node.x, node.y, node.z), ret]
                        else:
                            for sub in node.back_children:
                                child = sub()
                                if (child.x, child.y, child.z) in visited:
                                    ret.append([(child.x, child.y, child.z), ()])
                                else:
                                    visited.add((node.x, node.y, node.z))
                                    ret.append(walk_tree(child, visited, 'back'))
                            return [(node.x, node.y, node.z), ret]
                    fore_tree = walk_tree(node_map[0][0][0], set(), 'fore')
                    back_tree = walk_tree(node_map[-1][-1][-1], set(), 'back')
                    steps = [[[node.number for node in line] for line in plane]for plane in node_map]
                    return steps, answer, fore_tree, back_tree, isolated
        else:
            double_check = False
    
def fill_number_3d(n, l, wallLR, wallUD, ladder, debug='disable'):
    return fill_number_3d_with_magic_port(n, l, wallLR, wallUD, ladder, {}, debug)

def summon_3d_magic_port(n,l, mpn, mpc):
    all_color = ['pink', 'skyblue', 'yellowgreen', 'orange', 'mediumpurple']
    all_type = list(range(1, 13))
    if mpn > 60 or mpn*mpc>n*n*l-2:
        return
    random.shuffle(all_color)
    random.shuffle(all_type)
    out = [(0, 0, 0), (n-1, n-1, l-1)]
    magic = {}
    for ti in range(mpn):
        ports = []
        while len(ports) < mpc:
            pos = random.randint(0, n-1), random.randint(0, n-1), random.randint(0, l-1)
            if pos in out:
                continue
            ports.append(pos)
            out.append(pos)
        magic[(all_type[ti%12], all_color[ti%5])] = ports
    return magic

def random_map_4d(n, l, c, r, s, v, p, q):
    wallLR, wallUD, _ = tuple(zip(*[random_map_3d(n, l, r, s, v, p) for _ in range(c)]))
    ladder = [[[[random.random()<=p for _ in range(n)] for _ in range(n)] for _ in range(l-1)] for _ in range(c)]
    tunnel = [[[[random.random()<=q for _ in range(n)] for _ in range(n)] for _ in range(l)] for _ in range(c-1)]
    ladder[0][0][0][0] = ladder[-1][-1][-1][-1] = tunnel[0][0][0][0] = tunnel[-1][-1][-1][-1] = False
    return wallLR, wallUD, ladder, tunnel

def summon_4d_magic_port(n,l, c, mpn, mpc):
    all_color = ['pink', 'skyblue', 'yellowgreen', 'orange', 'mediumpurple']
    all_type = list(range(1, 13))
    if mpn > 60 or mpn*mpc>n*n*l*c-2:
        return
    random.shuffle(all_color)
    random.shuffle(all_type)
    out = [(0, 0, 0, 0), (n-1, n-1, l-1, c-1)]
    magic = {}
    for ti in range(mpn):
        ports = []
        while len(ports) < mpc:
            pos = random.randint(0, n-1), random.randint(0, n-1), random.randint(0, l-1), random.randint(0, c-1)
            if pos in out:
                continue
            ports.append(pos)
            out.append(pos)
        magic[(all_type[ti%12], all_color[ti%5])] = ports
    return magic

def fill_number_4d_with_magic_port(n, l, c, wallLR, wallUD, ladder, tunnel, magic, debug='disable'):
    def spread_connected(source_node, mode):
        need_spread = []
        if mode == 'fore':
            for node in source_node.connected:
                node = node()
                if not node.in_fore_tree:
                    source_node.fore_children.append(weakref.ref(node))
                    node.fore_parent = weakref.ref(source_node)
                    node.in_fore_tree = True
                    need_spread.append(node)
        elif mode == 'back':
            for node in source_node.connected:
                node = node()
                if not node.in_back_tree:
                    source_node.back_children.append(weakref.ref(node))
                    node.back_parent = weakref.ref(source_node)
                    node.in_back_tree = True
                    need_spread.append(node)
        for node in need_spread:
            spread_connected(node, mode)
    class WeakableList(list): pass
    class Node:
        def __init__(self, x, y, z, w, wallLR, wallUD) -> None:
            self.in_fore_tree = False
            self.in_back_tree = False
            self.fore_parent = None
            self.back_parent = None
            self.fore_cannot_spread_in_stage1 = False
            self.back_cannot_summon_here_at_stage1 = False
            self.back_cannot_spread_in_stage1 = False
            self.back_cannot_spread_in_stage2 = False
            self.number = None
            self.x = x
            self.y = y
            self.z = z
            self.w = w
            # self.up = self.down = None
            self.connected = []
            self.wallLR = wallLR
            self.wallUD = wallUD
            self.fore_children = []  # List to track children in the fore tree
            self.back_children = []  # List to track children in the back tree
        
        def set_reference_table(self, reference):
            self.reference_table = weakref.ref(reference)
        
        def spread_fore(self, stage=1):
            can_spread_to = self.enum_fore(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            self.number = ter
            ret = 'success'
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, ter)
                if (terX, terY) == (self.x, self.y):
                    continue
                child_node = self.reference_table()[terY][terX]
                if not child_node.in_fore_tree:
                    child_node.in_fore_tree = True
                    child_node.fore_parent = weakref.ref(self)
                    self.fore_children.append(weakref.ref(child_node))  # Add to fore_children
                    spread_connected(child_node, 'fore')
                if child_node.in_back_tree:
                    self.in_back_tree = True
                    self.back_parent = weakref.ref(child_node)
                    child_node.back_children.append(weakref.ref(self))  # Add to back_children
                    node = child_node
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if not child_node.number:
                            continue
                        terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                        if (terX2, terY2) == (child_node.x, child_node.y):
                            continue
                        child_node2 = child_node.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(child_node)
                            child_node.fore_children.append(weakref.ref(child_node2))
                            spread_connected(child_node2, mode='fore')
                    while node.back_parent is not None:
                        node = node.back_parent()
                        node.in_fore_tree = True
                        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            if not node.number:
                                continue
                            terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                            if (terX2, terY2) == (node.x, node.y):
                                continue
                            child_node2 = node.reference_table()[terY2][terX2]
                            if not child_node2.in_fore_tree:
                                child_node2.in_fore_tree = True
                                child_node2.fore_parent = weakref.ref(node)
                                node.fore_children.append(weakref.ref(child_node2))
                                spread_connected(child_node2, 'fore')
                    node = self
                    while node.fore_parent is not None:
                        parent = node
                        node = node.fore_parent()
                        node.back_parent = weakref.ref(parent)
                        parent.back_children.append(weakref.ref(node))  # Add to back_children
                        node.in_back_tree = True
                        spread_connected(node, 'back')
                    ret = 'met'
            return ret
        
        def spread_back(self, stage=1):
            can_spread_to = self.enum_back(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            (terX, terY), s = ter
            # terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, d[0], d[1], s, True)
            child_node = self.reference_table()[terY][terX]
            child_node.in_back_tree = True
            child_node.back_parent = weakref.ref(self)
            child_node.number = s
            self.back_children.append(weakref.ref(child_node))  # Add to back_children
            spread_connected(child_node, 'back')
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                self.reference_table()[terY2][terX2].back_cannot_summon_here_at_stage1 = True
            if child_node.in_fore_tree:
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                    if (terX2, terY2) == (child_node.x, child_node.y):
                        continue
                    child_node2 = child_node.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(child_node)
                        child_node.fore_children.append(weakref.ref(child_node2))
                        spread_connected(child_node2, 'fore')
                node = child_node
                while node.fore_parent is not None:
                    parent = node
                    node = node.fore_parent()
                    node.back_parent = weakref.ref(parent)
                    parent.back_children.append(weakref.ref(node))  # Add to back_children
                    node.in_back_tree = True
                    spread_connected(node, 'back')
                node = self
                self.in_fore_tree = True
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    if not node.number:
                        continue
                    terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                    if (terX2, terY2) == (node.x, node.y):
                        continue
                    child_node2 = node.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(node)
                        node.fore_children.append(weakref.ref(child_node2))
                        spread_connected(child_node2, 'fore')
                while node.back_parent is not None:
                    node = node.back_parent()
                    node.in_fore_tree = True
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if not node.number:
                            continue
                        terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                        if (terX2, terY2) == (node.x, node.y):
                            continue
                        child_node2 = node.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(node)
                            node.fore_children.append(weakref.ref(child_node2))
                            spread_connected(child_node2, 'fore')
                return 'met'
            return 'success'
        
        def enum_fore(self, stage=1):
            result = []
            for s in range(1, 10):
                if stage == 1:
                    back_count = 0
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = (terX, terY) == (self.x, self.y) or not self.reference_table()[terY][terX].in_fore_tree
                        back_count += self.reference_table()[terY][terX].in_back_tree
                        if not condition or back_count >= 2:
                            condition = False
                            break
                    if condition:
                        result.append(s)
                elif stage == 2:
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = not self.reference_table()[terY][terX].in_back_tree
                        if not condition:
                            break
                    if condition:
                        result.append(s)
            return result
        
        def enum_back(self, stage=1):
            result = []
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                for s in range(1, 10):
                    ters = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s, True)
                    if not ters:
                        continue
                    for ter in ters:
                        terX, terY, _, _ = ter
                        if ((terX, terY), s) in result:
                            continue
                        if (self.reference_table()[terY][terX].in_fore_tree and stage == 2) or self.reference_table()[terY][terX].number is not None or (terX, terY) == (self.x, self.y) or (stage == 1 and self.reference_table()[terY][terX].back_cannot_summon_here_at_stage1):
                            continue
                        if stage == 2:
                            result.append(((terX, terY), s))
                        elif stage == 1:
                            for dx2, dy2 in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                                terX2, terY2, _, _ = util.move(self.wallLR, self.wallUD, terX, terY, dx2, dy2, s)
                                condition = (terX2, terY2) == (self.x, self.y) or (not self.reference_table()[terY2][terX2].in_back_tree)
                                if not condition:
                                    break
                            if condition:
                                result.append(((terX, terY), s))
            return result
        
        def __repr__(self):
            return f"Node({self.x}, {self.y}, {self.z}, {self.number}, in_fore_tree={self.in_fore_tree}, in_back_tree={self.in_back_tree})"
    node_map = [[WeakableList([Node(x, y, z, w, wallLR[w][z], wallUD[w][z]) for x in range(n)] for y in range(n)) for z in range(l)] for w in range(c)]
    for column in node_map:
        for plane in column:
            for line in plane:
                for node in line:
                    node.set_reference_table(plane)
    for w, column in enumerate(ladder):
        for z, interplane in enumerate(column):
            for y, line in enumerate(interplane):
                for x, connected in enumerate(line):
                    if connected:
                        node_map[w][z][y][x].connected.append(weakref.ref(node_map[w][z+1][y][x]))
                        node_map[w][z+1][y][x].connected.append(weakref.ref(node_map[w][z][y][x]))
    for w, intercolumn in enumerate(tunnel):
        for z, plane in enumerate(intercolumn):
            for y, line in enumerate(plane):
                for x, connected in enumerate(line):
                    if connected:
                        node_map[w][z][y][x].connected.append(weakref.ref(node_map[w+1][z][y][x]))
                        node_map[w+1][z][y][x].connected.append(weakref.ref(node_map[w][z][y][x]))
    for ports in magic.values():
        for p1 in ports:
            for p2 in ports:
                if p1 == p2:
                    continue
                node_map[p1[3]][p1[2]][p1[1]][p1[0]].connected.append(weakref.ref(node_map[p2[3]][p2[2]][p2[1]][p2[0]]))
    node_map[0][0][0][0].in_fore_tree = True
    node_map[-1][-1][-1][-1].in_back_tree = True
    node_map[-1][-1][-1][-1].number = 0
    node_list = []
    for column in node_map:
        for plane in column:
            for line in plane:
                node_list.extend(line)
    stage = 1
    double_check = False
    lst_print = 0
    while True:
        fore_cannot_spread = False
        back_cannot_spread = False
        fore_can_spread = [node for node in node_list if node.in_fore_tree and (not node.fore_cannot_spread_in_stage1 if stage == 1 else True) and node.number is None]
        # weight = [1/((n-node.x)**0.631+(n-node.y)**0.631)**(1/0.631) for node in fore_can_spread]
        weight = [1/((n-node.x)**0.631+(n-node.y)**0.631+3*(l-node.z)**0.631+3*(c-node.w)**0.631)**(1/0.631) for node in fore_can_spread]
        if fore_can_spread:
            result = (chosen := random.choices(fore_can_spread, weight)[0]).spread_fore(stage)
            if debug == 'full':
                print(stage, 'fore:', (chosen.x, chosen.y, chosen.z, chosen.w), result)
                for w, column in enumerate(node_map):
                    for z, plane in enumerate(column):
                        print((z, w), *[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in plane], sep='\n')
            if result == 'met':
                stage = 2
            elif result == 'fail':
                if stage == 1:
                    chosen.fore_cannot_spread_in_stage1 = True
                else:
                    chosen.number = 0
        else:
            fore_cannot_spread = True
        for _ in range(2):
            back_can_spread = [node for node in node_list if node.in_back_tree and (not node.back_cannot_spread_in_stage1 if stage == 1 else not node.back_cannot_spread_in_stage2)]
            # weight = [1/((1+node.x)**0.631+(1+node.y)**0.631)**(1/0.631) for node in back_can_spread]
            weight = [1/((1+node.x)**0.631+(1+node.y)**0.631+3*(1+node.z)**0.631+3*(1+node.w)**0.631)**(1/0.631) for node in back_can_spread]
            if back_can_spread:
                result = (chosen := random.choices(back_can_spread, weight)[0]).spread_back(stage)
                if debug == 'full':
                    print(stage, 'back:', (chosen.x, chosen.y, chosen.z, chosen.w), result)
                    for w, column in enumerate(node_map):
                        for z, plane in enumerate(column):
                            print((z, w), *[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in plane], sep='\n')
                if result == 'met':
                    stage = 2
                elif result == 'fail':
                    if stage == 1:
                        chosen.back_cannot_spread_in_stage1 = True
                    else:
                        chosen.back_cannot_spread_in_stage2 = True
            else:
                back_cannot_spread = True
        if debug == 'digest' and time.time() - lst_print >= 3:
            lst_print = time.time()
            total = filled = 0
            for node in node_list:
                total += 1
                if node.number:
                    filled += 1
            print(f'[Stage {stage}] |{"#"*int(filled/total*80):<80}| {filled/total:.2%}')
        if fore_cannot_spread and back_cannot_spread:
            if not double_check:
                double_check = True
            else:
                if stage == 1:
                    return None
                else:
                    isolated = []
                    isolated_nodes = [node for node in node_list if node.number is None]
                    for node in isolated_nodes:
                        node.number = random.randint(1, 9)
                        isolated.append((node.x, node.y, node.z, node.w))
                    answer = []
                    node = node_map[0][0][0][0]
                    while node != node_map[-1][-1][-1][-1]:
                        answer.append((node.x, node.y, node.z, node.w))
                        if node.back_parent is not None:
                            node = node.back_parent()
                        else:
                            node = next(filter(lambda n: n().in_back_tree, node.fore_children))()
                    answer.append((node.x, node.y, node.z, node.w))
                    def walk_tree(node, visited, mode='fore'):
                        ret = []
                        if mode == 'fore':
                            for sub in node.fore_children:
                                child = sub()
                                if (child.x, child.y, child.z, child.w) in visited:
                                    ret.append([(child.x, child.y, child.z, child.w), ()])
                                else:
                                    visited.add((node.x, node.y, node.z, node.w))
                                    ret.append(walk_tree(child, visited, 'fore'))
                            return [(node.x, node.y, node.z, node.w), ret]
                        else:
                            for sub in node.back_children:
                                child = sub()
                                if (child.x, child.y, child.z, child.w) in visited:
                                    ret.append([(child.x, child.y, child.z, child.w), ()])
                                else:
                                    visited.add((node.x, node.y, node.z, node.w))
                                    ret.append(walk_tree(child, visited, 'back'))
                            return [(node.x, node.y, node.z, node.w), ret]
                    fore_tree = walk_tree(node_map[0][0][0][0], set(), 'fore')
                    back_tree = walk_tree(node_map[-1][-1][-1][-1], set(), 'back')
                    steps = [[[[node.number for node in line] for line in plane] for plane in column] for column in node_map]
                    return steps, answer, fore_tree, back_tree, isolated
        else:
            double_check = False
    
def fill_number_4d(n, l, c, wallLR, wallUD, ladder, tunnel, debug='disable'):
    return fill_number_4d_with_magic_port(n, l, c, wallLR, wallUD, ladder, tunnel, {}, debug)

def random_map_5d(n, l, c, p, r, s, v, pp, pq, pr):
    wallLR, wallUD, _, _ = tuple(zip(*[random_map_4d(n, l, c, r, s, v, pp, pq) for _ in range(p)]))
    ladder = [[[[[random.random()<=pp for _ in range(n)] for _ in range(n)] for _ in range(l-1)] for _ in range(c)] for _ in range(p)]
    tunnel = [[[[[random.random()<=pq for _ in range(n)] for _ in range(n)] for _ in range(l)] for _ in range(c-1)] for _ in range(p)]
    transp = [[[[[random.random()<=pr for _ in range(n)] for _ in range(n)] for _ in range(l)] for _ in range(c)] for _ in range(p-1)]
    ladder[0][0][0][0][0] = ladder[-1][-1][-1][-1][-1] = tunnel[0][0][0][0][0] = tunnel[-1][-1][-1][-1][-1] = transp[0][0][0][0][0] = transp[-1][-1][-1][-1][-1] = False
    return wallLR, wallUD, ladder, tunnel, transp

def summon_5d_magic_port(n, l, c, p, mpn, mpc):
    all_color = ['pink', 'skyblue', 'yellowgreen', 'orange', 'mediumpurple']
    all_type = list(range(1, 13))
    if mpn > 60 or mpn*mpc>n*n*l*c*p-2:
        return
    random.shuffle(all_color)
    random.shuffle(all_type)
    out = [(0, 0, 0, 0, 0), (n-1, n-1, l-1, c-1, p-1)]
    magic = {}
    for ti in range(mpn):
        ports = []
        while len(ports) < mpc:
            pos = random.randint(0, n-1), random.randint(0, n-1), random.randint(0, l-1), random.randint(0, c-1), random.randint(0, p-1)
            if pos in out:
                continue
            ports.append(pos)
            out.append(pos)
        magic[(all_type[ti%12], all_color[ti%5])] = ports
    return magic

def fill_number_5d_with_magic_port(n, l, c, p, wallLR, wallUD, ladder, tunnel, transp, magic, debug='disable'):
    def spread_connected(source_node, mode):
        need_spread = []
        if mode == 'fore':
            for node in source_node.connected:
                node = node()
                if not node.in_fore_tree:
                    source_node.fore_children.append(weakref.ref(node))
                    node.fore_parent = weakref.ref(source_node)
                    node.in_fore_tree = True
                    need_spread.append(node)
        elif mode == 'back':
            for node in source_node.connected:
                node = node()
                if not node.in_back_tree:
                    source_node.back_children.append(weakref.ref(node))
                    node.back_parent = weakref.ref(source_node)
                    node.in_back_tree = True
                    need_spread.append(node)
        for node in need_spread:
            spread_connected(node, mode)
    class WeakableList(list): pass
    class Node:
        def __init__(self, x, y, z, w, p, wallLR, wallUD) -> None:
            self.in_fore_tree = False
            self.in_back_tree = False
            self.fore_parent = None
            self.back_parent = None
            self.fore_cannot_spread_in_stage1 = False
            self.back_cannot_summon_here_at_stage1 = False
            self.back_cannot_spread_in_stage1 = False
            self.back_cannot_spread_in_stage2 = False
            self.number = None
            self.x = x
            self.y = y
            self.z = z
            self.w = w
            self.p = p
            # self.up = self.down = None
            self.connected = []
            self.wallLR = wallLR
            self.wallUD = wallUD
            self.fore_children = []  # List to track children in the fore tree
            self.back_children = []  # List to track children in the back tree
        
        def set_reference_table(self, reference):
            self.reference_table = weakref.ref(reference)
        
        def spread_fore(self, stage=1):
            can_spread_to = self.enum_fore(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            self.number = ter
            ret = 'success'
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, ter)
                if (terX, terY) == (self.x, self.y):
                    continue
                child_node = self.reference_table()[terY][terX]
                if not child_node.in_fore_tree:
                    child_node.in_fore_tree = True
                    child_node.fore_parent = weakref.ref(self)
                    self.fore_children.append(weakref.ref(child_node))  # Add to fore_children
                    spread_connected(child_node, 'fore')
                if child_node.in_back_tree:
                    self.in_back_tree = True
                    self.back_parent = weakref.ref(child_node)
                    child_node.back_children.append(weakref.ref(self))  # Add to back_children
                    node = child_node
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if not child_node.number:
                            continue
                        terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                        if (terX2, terY2) == (child_node.x, child_node.y):
                            continue
                        child_node2 = child_node.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(child_node)
                            child_node.fore_children.append(weakref.ref(child_node2))
                            spread_connected(child_node2, mode='fore')
                    while node.back_parent is not None:
                        node = node.back_parent()
                        node.in_fore_tree = True
                        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                            if not node.number:
                                continue
                            terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                            if (terX2, terY2) == (node.x, node.y):
                                continue
                            child_node2 = node.reference_table()[terY2][terX2]
                            if not child_node2.in_fore_tree:
                                child_node2.in_fore_tree = True
                                child_node2.fore_parent = weakref.ref(node)
                                node.fore_children.append(weakref.ref(child_node2))
                                spread_connected(child_node2, 'fore')
                    node = self
                    while node.fore_parent is not None:
                        parent = node
                        node = node.fore_parent()
                        node.back_parent = weakref.ref(parent)
                        parent.back_children.append(weakref.ref(node))  # Add to back_children
                        node.in_back_tree = True
                        spread_connected(node, 'back')
                    ret = 'met'
            return ret
        
        def spread_back(self, stage=1):
            can_spread_to = self.enum_back(stage)
            if not can_spread_to:
                return 'fail'
            ter = random.choice(can_spread_to)
            (terX, terY), s = ter
            # terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, d[0], d[1], s, True)
            child_node = self.reference_table()[terY][terX]
            child_node.in_back_tree = True
            child_node.back_parent = weakref.ref(self)
            child_node.number = s
            self.back_children.append(weakref.ref(child_node))  # Add to back_children
            spread_connected(child_node, 'back')
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                self.reference_table()[terY2][terX2].back_cannot_summon_here_at_stage1 = True
            if child_node.in_fore_tree:
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    terX2, terY2, _, _ = util.move(child_node.wallLR, child_node.wallUD, child_node.x, child_node.y, dx, dy, child_node.number)
                    if (terX2, terY2) == (child_node.x, child_node.y):
                        continue
                    child_node2 = child_node.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(child_node)
                        child_node.fore_children.append(weakref.ref(child_node2))
                        spread_connected(child_node2, 'fore')
                node = child_node
                while node.fore_parent is not None:
                    parent = node
                    node = node.fore_parent()
                    node.back_parent = weakref.ref(parent)
                    parent.back_children.append(weakref.ref(node))  # Add to back_children
                    node.in_back_tree = True
                    spread_connected(node, 'back')
                node = self
                self.in_fore_tree = True
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    if not node.number:
                        continue
                    terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                    if (terX2, terY2) == (node.x, node.y):
                        continue
                    child_node2 = node.reference_table()[terY2][terX2]
                    if not child_node2.in_fore_tree:
                        child_node2.in_fore_tree = True
                        child_node2.fore_parent = weakref.ref(node)
                        node.fore_children.append(weakref.ref(child_node2))
                        spread_connected(child_node2, 'fore')
                while node.back_parent is not None:
                    node = node.back_parent()
                    node.in_fore_tree = True
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if not node.number:
                            continue
                        terX2, terY2, _, _ = util.move(node.wallLR, node.wallUD, node.x, node.y, dx, dy, node.number)
                        if (terX2, terY2) == (node.x, node.y):
                            continue
                        child_node2 = node.reference_table()[terY2][terX2]
                        if not child_node2.in_fore_tree:
                            child_node2.in_fore_tree = True
                            child_node2.fore_parent = weakref.ref(node)
                            node.fore_children.append(weakref.ref(child_node2))
                            spread_connected(child_node2, 'fore')
                return 'met'
            return 'success'
        
        def enum_fore(self, stage=1):
            result = []
            for s in range(1, 10):
                if stage == 1:
                    back_count = 0
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = (terX, terY) == (self.x, self.y) or not self.reference_table()[terY][terX].in_fore_tree
                        back_count += self.reference_table()[terY][terX].in_back_tree
                        if not condition or back_count >= 2:
                            condition = False
                            break
                    if condition:
                        result.append(s)
                elif stage == 2:
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        terX, terY, _, _ = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s)
                        condition = not self.reference_table()[terY][terX].in_back_tree
                        if not condition:
                            break
                    if condition:
                        result.append(s)
            return result
        
        def enum_back(self, stage=1):
            result = []
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                for s in range(1, 10):
                    ters = util.move(self.wallLR, self.wallUD, self.x, self.y, dx, dy, s, True)
                    if not ters:
                        continue
                    for ter in ters:
                        terX, terY, _, _ = ter
                        if ((terX, terY), s) in result:
                            continue
                        if (self.reference_table()[terY][terX].in_fore_tree and stage == 2) or self.reference_table()[terY][terX].number is not None or (terX, terY) == (self.x, self.y) or (stage == 1 and self.reference_table()[terY][terX].back_cannot_summon_here_at_stage1):
                            continue
                        if stage == 2:
                            result.append(((terX, terY), s))
                        elif stage == 1:
                            for dx2, dy2 in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                                terX2, terY2, _, _ = util.move(self.wallLR, self.wallUD, terX, terY, dx2, dy2, s)
                                condition = (terX2, terY2) == (self.x, self.y) or (not self.reference_table()[terY2][terX2].in_back_tree)
                                if not condition:
                                    break
                            if condition:
                                result.append(((terX, terY), s))
            return result
        
        def __repr__(self):
            return f"Node({self.x}, {self.y}, {self.z}, {self.w}, {self.p}, {self.number}, in_fore_tree={self.in_fore_tree}, in_back_tree={self.in_back_tree})"
    node_map = [[[WeakableList([Node(x, y, z, w, pi, wallLR[pi][w][z], wallUD[pi][w][z]) for x in range(n)] for y in range(n)) for z in range(l)] for w in range(c)] for pi in range(p)]
    for page in node_map:
        for column in page:
            for plane in column:
                for line in plane:
                    for node in line:
                        node.set_reference_table(plane)
    for pi, page in enumerate(ladder):
        for w, column in enumerate(page):
            for z, interplane in enumerate(column):
                for y, line in enumerate(interplane):
                    for x, connected in enumerate(line):
                        if connected:
                            node_map[pi][w][z][y][x].connected.append(weakref.ref(node_map[pi][w][z+1][y][x]))
                            node_map[pi][w][z+1][y][x].connected.append(weakref.ref(node_map[pi][w][z][y][x]))
    for pi, page in enumerate(tunnel):
        for w, intercolumn in enumerate(page):
            for z, plane in enumerate(intercolumn):
                for y, line in enumerate(plane):
                    for x, connected in enumerate(line):
                        if connected:
                            node_map[pi][w][z][y][x].connected.append(weakref.ref(node_map[pi][w+1][z][y][x]))
                            node_map[pi][w+1][z][y][x].connected.append(weakref.ref(node_map[pi][w][z][y][x]))
    for pi, interpage in enumerate(transp):
        for w, column in enumerate(interpage):
            for z, plane in enumerate(column):
                for y, line in enumerate(plane):
                    for x, connected in enumerate(line):
                        if connected:
                            node_map[pi][w][z][y][x].connected.append(weakref.ref(node_map[pi+1][w][z][y][x]))
                            node_map[pi+1][w][z][y][x].connected.append(weakref.ref(node_map[pi][w][z][y][x]))
    for ports in magic.values():
        for p1 in ports:
            for p2 in ports:
                if p1 == p2:
                    continue
                node_map[p1[4]][p1[3]][p1[2]][p1[1]][p1[0]].connected.append(weakref.ref(node_map[p2[4]][p2[3]][p2[2]][p2[1]][p2[0]]))
    node_map[0][0][0][0][0].in_fore_tree = True
    node_map[-1][-1][-1][-1][-1].in_back_tree = True
    node_map[-1][-1][-1][-1][-1].number = 0
    node_list = []
    for page in node_map:
        for column in page:
            for plane in column:
                for line in plane:
                    node_list.extend(line)
    stage = 1
    double_check = False
    lst_print = 0
    while True:
        fore_cannot_spread = False
        back_cannot_spread = False
        fore_can_spread = [node for node in node_list if node.in_fore_tree and (not node.fore_cannot_spread_in_stage1 if stage == 1 else True) and node.number is None]
        # weight = [1/((n-node.x)**0.631+(n-node.y)**0.631)**(1/0.631) for node in fore_can_spread]
        weight = [1/((n-node.x)**0.631+(n-node.y)**0.631+3*(l-node.z)**0.631+3*(c-node.w)**0.631+3*(p-node.p)**0.631)**(1/0.631) for node in fore_can_spread]
        if fore_can_spread:
            result = (chosen := random.choices(fore_can_spread, weight)[0]).spread_fore(stage)
            if debug == 'full':
                print(stage, 'fore:', (chosen.x, chosen.y, chosen.z, chosen.w, chosen.p), result)
                for pi, page in enumerate(node_map):
                    for w, column in enumerate(page):
                        for z, plane in enumerate(column):
                            print((z, w, pi), *[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in plane], sep='\n')
            if result == 'met':
                stage = 2
            elif result == 'fail':
                if stage == 1:
                    chosen.fore_cannot_spread_in_stage1 = True
                else:
                    chosen.number = 0
        else:
            fore_cannot_spread = True
        for _ in range(2):
            back_can_spread = [node for node in node_list if node.in_back_tree and (not node.back_cannot_spread_in_stage1 if stage == 1 else not node.back_cannot_spread_in_stage2)]
            # weight = [1/((1+node.x)**0.631+(1+node.y)**0.631)**(1/0.631) for node in back_can_spread]
            weight = [1/((1+node.x)**0.631+(1+node.y)**0.631+3*(1+node.z)**0.631+3*(1+node.w)**0.631+3*(1+node.p)**0.631)**(1/0.631) for node in back_can_spread]
            if back_can_spread:
                result = (chosen := random.choices(back_can_spread, weight)[0]).spread_back(stage)
                if debug == 'full':
                    print(stage, 'back:', (chosen.x, chosen.y, chosen.z, chosen.w, chosen.p), result)
                    for pi, page in enumerate(node_map):
                        for w, column in enumerate(page):
                            for z, plane in enumerate(column):
                                print((z, w, pi), *[[f'{node.number if node.number is not None else "X"}{"F" if node.in_fore_tree else " "}{"B" if node.in_back_tree else " "}' for node in line] for line in plane], sep='\n')
                if result == 'met':
                    stage = 2
                elif result == 'fail':
                    if stage == 1:
                        chosen.back_cannot_spread_in_stage1 = True
                    else:
                        chosen.back_cannot_spread_in_stage2 = True
            else:
                back_cannot_spread = True
        if debug == 'digest' and time.time() - lst_print >= 3:
            lst_print = time.time()
            total = filled = 0
            for node in node_list:
                total += 1
                if node.number:
                    filled += 1
            print(f'[Stage {stage}] |{"#"*int(filled/total*80):<80}| {filled/total:.2%}')
        if fore_cannot_spread and back_cannot_spread:
            if not double_check:
                double_check = True
            else:
                if stage == 1:
                    return None
                else:
                    isolated = []
                    isolated_nodes = [node for node in node_list if node.number is None]
                    for node in isolated_nodes:
                        node.number = random.randint(1, 9)
                        isolated.append((node.x, node.y, node.z, node.w, node.p))
                    answer = []
                    node = node_map[0][0][0][0][0]
                    while node != node_map[-1][-1][-1][-1][-1]:
                        answer.append((node.x, node.y, node.z, node.w, node.p))
                        if node.back_parent is not None:
                            node = node.back_parent()
                        else:
                            node = next(filter(lambda n: n().in_back_tree, node.fore_children))()
                    answer.append((node.x, node.y, node.z, node.w, node.p))
                    def walk_tree(node, visited, mode='fore'):
                        ret = []
                        if mode == 'fore':
                            for sub in node.fore_children:
                                child = sub()
                                if (child.x, child.y, child.z, child.w, child.p) in visited:
                                    ret.append([(child.x, child.y, child.z, child.w, child.p), ()])
                                else:
                                    visited.add((node.x, node.y, node.z, node.w, node.p))
                                    ret.append(walk_tree(child, visited, 'fore'))
                            return [(node.x, node.y, node.z, node.w, node.p), ret]
                        else:
                            for sub in node.back_children:
                                child = sub()
                                if (child.x, child.y, child.z, child.w, child.p) in visited:
                                    ret.append([(child.x, child.y, child.z, child.w, child.p), ()])
                                else:
                                    visited.add((node.x, node.y, node.z, node.w, node.p))
                                    ret.append(walk_tree(child, visited, 'back'))
                            return [(node.x, node.y, node.z, node.w, node.p), ret]
                    fore_tree = walk_tree(node_map[0][0][0][0][0], set(), 'fore')
                    back_tree = walk_tree(node_map[-1][-1][-1][-1][-1], set(), 'back')
                    steps = [[[[[node.number for node in line] for line in plane] for plane in column] for column in page] for page in node_map]
                    return steps, answer, fore_tree, back_tree, isolated
        else:
            double_check = False
    
def fill_number_5d(n, l, c, p, wallLR, wallUD, ladder, tunnel, transp, debug='disable'):
    return fill_number_5d_with_magic_port(n, l, c, p, wallLR, wallUD, ladder, tunnel, transp, {}, debug)

def main():
    import visualize
    N = 10
    wallLR, wallUD = random_map(N, 0.1, 0.95, 0)
    # wallLR, wallUD = random_map(N, 0, 0.1, 0)
    steps, answer, fore_tree, back_tree, isolated = fill_number(N, wallLR, wallUD)
    base = visualize.draw_base(N, wallLR, wallUD, steps, False, 'question.png')
    visualize.draw_tree(base, fore_tree, 'blue')
    visualize.dye_area(base, fore_tree, 'blue', -3)
    visualize.draw_tree(base, back_tree, 'pink')
    visualize.dye_area(base, back_tree, 'pink', 3)
    visualize.dye_area(base, isolated, 'green', 0)
    visualize.draw_answer(base, answer, 'red')
    visualize.dye_area(base, answer, 'red', 0)
    print(isolated)
    base.show()
    base.save('answer.png')
    util.save(wallLR, wallUD, steps, 'question.json')

def main_3d():
    import visualize
    N = 100
    L = 5
    wallLR, wallUD, ladder = random_map_3d(N, L, 0.05, 0.95, 0, 0.25)
    steps, answer, fore_tree, back_tree, isolated = fill_number_3d(N, L, wallLR, wallUD, ladder, 'digest')
    base = visualize.draw_base_3d(N, L, wallLR, wallUD, ladder, steps, False, save='question3d.png')
    visualize.draw_tree_3d(N, base, fore_tree, 'blue')
    visualize.dye_area_3d(N, base, fore_tree, 'blue', -3)
    visualize.draw_tree_3d(N, base, back_tree, 'pink')
    visualize.dye_area_3d(N, base, back_tree, 'pink', 3)
    visualize.dye_area_3d(N, base, isolated, 'green', 0)
    visualize.draw_answer_3d(N, base, answer, 'red')
    visualize.dye_area_3d(N, base, answer, 'red', 0)
    print(isolated)
    base.show()
    base.save('answer3d.png')
    util.save_3d(wallLR, wallUD, ladder, steps, 'question3d.json')

def main_3d_with_magic_port():
    import visualize
    N = 10
    L = 5
    wallLR, wallUD, ladder = random_map_3d(N, L, 0.5, 0.95, 0, 0.5)
    magic = summon_3d_magic_port(N, L, 5, 8)
    steps, answer, fore_tree, back_tree, isolated = fill_number_3d_with_magic_port(N, L, wallLR, wallUD, ladder, magic, 'digest')
    base = visualize.draw_base_3d_with_magic_port(N, L, wallLR, wallUD, ladder, magic, steps, False, save='question3d.png')
    visualize.draw_tree_3d(N, base, fore_tree, 'blue')
    visualize.dye_area_3d(N, base, fore_tree, 'blue', -3)
    visualize.draw_tree_3d(N, base, back_tree, 'pink')
    visualize.dye_area_3d(N, base, back_tree, 'pink', 3)
    visualize.dye_area_3d(N, base, isolated, 'green', 0)
    visualize.draw_answer_3d(N, base, answer, 'red')
    visualize.dye_area_3d(N, base, answer, 'red', 0)
    print(isolated)
    base.show()
    base.save('answer3d.png')
    util.save_3d(wallLR, wallUD, ladder, steps, 'question3d.json')

def main_4d_with_magic_port():
    import visualize
    N = 100
    L = 3
    C = 3
    wallLR, wallUD, ladder, tunnel = random_map_4d(N, L, C, 0.05, 0.95, 0, 0.1, 0.1)
    magic = summon_4d_magic_port(N, L, C, 5, 3)
    steps, answer, fore_tree, back_tree, isolated = fill_number_4d_with_magic_port(N, L, C, wallLR, wallUD, ladder, tunnel, magic, 'digest')
    base = visualize.draw_base_4d_with_magic_port(N, L, C, wallLR, wallUD, ladder, tunnel, magic, steps, False, save='question4d.png')
    visualize.draw_tree_4d(N, base, fore_tree, 'blue')
    visualize.dye_area_4d(N, base, fore_tree, 'blue', -3)
    visualize.draw_tree_4d(N, base, back_tree, 'pink')
    visualize.dye_area_4d(N, base, back_tree, 'pink', 3)
    visualize.dye_area_4d(N, base, isolated, 'green', 0)
    visualize.draw_answer_4d(N, base, answer, 'red')
    visualize.dye_area_4d(N, base, answer, 'red', 0)
    print(isolated)
    base.show()
    base.save('answer4d.png')

def main_5d_with_magic_port():
    import visualize
    N = 10
    L = 4
    C = 2
    P = 2
    wallLR, wallUD, ladder, tunnel, transp = random_map_5d(N, L, C, P, 0.05, 0.95, 0, 0.1, 0.1, 0.01)
    magic = summon_5d_magic_port(N, L, C, P, 5, 3)
    steps, answer, fore_tree, back_tree, isolated = fill_number_5d_with_magic_port(N, L, C, P, wallLR, wallUD, ladder, tunnel, transp, magic, 'digest')
    base = visualize.draw_base_5d_with_magic_port(N, L, C, P, wallLR, wallUD, ladder, tunnel, transp, magic, steps, save='question5d.png')
    visualize.draw_tree_5d(N, base, fore_tree, 'blue')
    visualize.dye_area_5d(N, base, fore_tree, 'blue', -3)
    visualize.draw_tree_5d(N, base, back_tree, 'pink')
    visualize.dye_area_5d(N, base, back_tree, 'pink', 3)
    visualize.dye_area_5d(N, base, isolated, 'green', 0)
    visualize.draw_answer_5d(N, base, answer, 'red')
    visualize.dye_area_5d(N, base, answer, 'red', 0)
    print(isolated)
    # base.show()
    # base.save('answer4d.png')
    util.save_5d_imgs(base, 'answer5d.png')

if __name__ == '__main__':
    main_5d_with_magic_port()
