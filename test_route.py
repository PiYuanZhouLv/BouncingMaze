import random
from matplotlib import pyplot as plt
import numpy as np

class AntColonyWithT:
    def __init__(self, n=10, ants=20, T=0.5, rho_base=0.1, max_iter=100):
        """
        :param n: 网格尺寸 (n x n)
        :param ants: 蚂蚁数量
        :param T: 曲折度参数 [0=直线优先, 1=高度曲折]‌:ml-citation{ref="3" data="citationList"}
        :param rho_base: 基础信息素挥发系数‌:ml-citation{ref="8" data="citationList"}
        :param max_iter: 最大迭代次数
        """
        self.n = n
        self.ants = ants
        self.T = T
        self.rho_base = rho_base
        self.max_iter = max_iter
        self.start = (0, 0)
        self.end = (n-1, n-1)
        
        # 动态参数计算
        self.alpha = 1.0 + 2 * T            # 信息素权重系数，T↑时加强随机性‌:ml-citation{ref="3" data="citationList"}
        self.beta = max(3.0 - 3 * T, 0.1)   # 启发式因子，T↑时降低目标导向性‌:ml-citation{ref="3" data="citationList"}
        self.rho = self.rho_base + 0.9 * T  # 信息素挥发速率，T↑时加速挥发‌:ml-citation{ref="8" data="citationList"}
        
        # 初始化信息素矩阵（每个节点的四个方向）
        self.pheromone = np.ones((n, n, 4)) * 0.01  # 方向：右、下、左、上‌:ml-citation{ref="4" data="citationList"}

    def get_direction_probability(self, x, y, visited):
        """计算移动方向的动态概率（结合T值）"""
        probs = []
        directions = [
            ('right', 0, 1),  # 右
            ('down', 1, 0),   # 下
            ('left', 0, -1),  # 左
            ('up', -1, 0)     # 上
        ]
        
        for idx, (name, dx, dy) in enumerate(directions):
            # 计算最大允许步长（1~9步）
            if dx != 0:  # 垂直方向
                max_step = min(9, (self.n-1 - x) if dx > 0 else x)
            else:        # 水平方向
                max_step = min(9, (self.n-1 - y) if dy > 0 else y)
            
            if max_step < 1:
                continue  # 无法移动
            
            # 动态步长选择（T越大，步长越小）
            step = max(1, int((1 - self.T) * max_step) + random.randint(0, 1))
            step = min(step, max_step)
            new_x = x + dx * step
            new_y = y + dy * step
            
            # 计算启发值（与目标距离成反比）
            distance = abs(self.end[0] - new_x) + abs(self.end[1] - new_y)
            heuristic = 1 / (distance + 1e-6)
            
            # 信息素与启发式综合概率
            pheromone_val = self.pheromone[x, y, idx]
            prob = (pheromone_val ** self.alpha) * (heuristic ** self.beta)
            probs.append((idx, prob))
        
        if not probs:
            return None
        
        # 归一化概率
        total = sum(p for _, p in probs)
        return [(idx, p / total) for idx, p in probs]

    def generate_path(self):
        """生成路径（主算法流程）"""
        best_path = None
        best_length = float('inf')
        
        for _ in range(self.max_iter):
            paths = []
            for _ in range(self.ants):
                path = [self.start]
                visited = set([self.start])
                dead_end = False
                
                while path[-1] != self.end and not dead_end:
                    x, y = path[-1]
                    prob_dist = self.get_direction_probability(x, y, visited)
                    
                    if not prob_dist:
                        dead_end = True
                        break
                    
                    # 根据概率选择方向
                    idxs, probs = zip(*prob_dist)
                    chosen_idx = random.choices(idxs, weights=probs, k=1)[0]
                    dir_name, dx, dy = [
                        ('right', 0, 1), ('down', 1, 0), 
                        ('left', 0, -1), ('up', -1, 0)
                    ][chosen_idx]
                    
                    # 移动并更新路径
                    max_step = min(9, (self.n-1 - x) if dx >0 else x) if dx !=0 else min(9, (self.n-1 - y) if dy>0 else y)
                    step = max(1, int((1 - self.T) * max_step) + random.randint(0, 1))
                    new_x = x + dx * step
                    new_y = y + dy * step
                    new_pos = (new_x, new_y)
                    
                    if new_pos not in visited:
                        path.append(new_pos)
                        visited.add(new_pos)
                    else:
                        # 回溯机制（最多3步）
                        for _ in range(3):
                            if len(path) > 1:
                                path.pop()
                            else:
                                dead_end = True
                                break
                
                if not dead_end and len(path) < best_length:
                    best_path = path.copy()
                    best_length = len(path)
                paths.append(path)
            
            # 信息素更新（仅最优路径增强）
            if best_path:
                self.pheromone *= (1 - self.rho)  # 挥发‌:ml-citation{ref="8" data="citationList"}
                for i in range(len(best_path)-1):
                    x1, y1 = best_path[i]
                    x2, y2 = best_path[i+1]
                    dx = x2 - x1
                    dy = y2 - y1
                    if dx > 0: dir_idx = 1  # 下
                    elif dx < 0: dir_idx = 3  # 上
                    elif dy > 0: dir_idx = 0  # 右
                    else: dir_idx = 2  # 左
                    self.pheromone[x1, y1, dir_idx] += (1 - self.T) * 0.5  # T↑时增强幅度降低‌:ml-citation{ref="1" data="citationList"}
        
        return best_path

def visualize_path(path, n, T):
    """可视化路径"""
    plt.figure(figsize=(8, 8))
    plt.xlim(-0.5, n-0.5)
    plt.ylim(-0.5, n-0.5)
    
    # 绘制网格
    plt.grid(True, linestyle='--', alpha=0.7)
    
    # 绘制路径（注意坐标系转换）
    xs, ys = zip(*path)
    plt.plot(ys, xs, 'b-o', linewidth=2, markersize=8, markerfacecolor='orange')
    
    # 标记起点终点
    plt.scatter(0, 0, c='green', s=200, marker='s', edgecolor='black')  # 起点
    plt.scatter(n-1, n-1, c='red', s=200, marker='s', edgecolor='black')  # 终点
    
    plt.title(f"T = {T} (Path Length: {len(path)} steps)")
    plt.gca().invert_yaxis()  # 保持矩阵坐标系
    plt.show()

# 测试不同T值
if __name__ == "__main__":
    n = 30  # 10x10网格
    
    # 测试不同曲折度参数
    test_T_values = [0.1, 0.3, 0.7, 0.8]
    
    for T in test_T_values:
        planner = AntColonyWithT(n=n, ants=30, T=T, rho_base=0.1, max_iter=100)
        path = planner.generate_path()
        print("生成路径:")
        print(" -> ".join([f"({x},{y})" for (x,y) in path]))
        visualize_path(path, n, T)

