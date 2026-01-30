class StaircaseBettingSystem:
    def __init__(self, base_levels: list):
        """
        三层楼梯缆投注系统
        :param base_levels: 三层基码列表，示例:
            [[1, 2, 3, 4, 5],   # 第一层基码序列
             [2, 4, 6, 8, 10],  # 第二层基码序列
             [3, 6, 9, 12, 15]] # 第三层基码序列
        """
        # 验证输入结构
        if len(base_levels) != 3 or not all(isinstance(level, list) for level in base_levels):
            raise ValueError("必须提供三层基码列表，每层为数字列表")

        self.base_levels = base_levels
        self.current_level = 0  # 当前层级(0-2)
        # 每层的当前索引位置（独立存储）
        self.level_index = [0, 0, 0]
        # 下注历史记录：存储元组(层级, 索引位置, 下注额)
        self.bet_history = []

    
    def get_bet(self) -> int:
        """获取当前下注额并记录历史"""
        level_idx = self.level_index[self.current_level]
        current_bet = self.base_levels[self.current_level][level_idx]

        # 记录下注信息（层级, 索引位置, 下注额）
        self.bet_history.append(
            (self.current_level, level_idx, current_bet)
        )
        return current_bet

    def update(self, win: bool):
        """根据胜负结果更新状态"""
        current_level = self.current_level
        current_idx = self.level_index[current_level]
        max_idx = len(self.base_levels[current_level]) - 1

        if win:
            # 胜利时降级逻辑
            if current_idx > 0:
                # 当前层内后退一步
                self.level_index[current_level] -= 1
            elif current_level > 0:
                # 当前层起点胜利：降级至下一层起点
                self.current_level -= 1
        else:
            # 失败时升级逻辑
            if current_idx < max_idx:
                # 当前层内前进一步
                self.level_index[current_level] += 1
            elif current_level < 2:
                # 当前层终点失败：升级至上一层起点
                self.current_level += 1
                self.level_index[current_level] = 0  # 新层从头开始
    def update_sj(self, loss: bool):
        """根据胜负结果更新状态"""
        current_level = self.current_level
        current_idx = self.level_index[current_level]
        max_idx = len(self.base_levels[current_level]) - 1

        if loss:
            # 胜利时降级逻辑
            if current_idx > 0:
                # 当前层内后退一步
                self.level_index[current_level] -= 1
            elif current_level > 0:
                # 当前层起点胜利：降级至下一层起点
                self.current_level -= 1
        else:
            # 失败时升级逻辑
            if current_idx < max_idx:
                # 当前层内前进一步
                self.level_index[current_level] += 1
            elif current_level < 2:
                # 当前层终点失败：升级至上一层起点
                self.current_level += 1
                self.level_index[current_level] = 0  # 新层从头开始

    def get_status(self) -> dict:
        """返回当前状态快照"""
        return {
            "current_level": self.current_level,
            "level_index": self.level_index[:],  # 返回副本
            "current_bet": self.get_bet(),
            "level1": self.base_levels[0][self.level_index[0]],
            "level2": self.base_levels[1][self.level_index[1]],
            "level3": self.base_levels[2][self.level_index[2]]
        }

    def get_bet_sequence(self) -> list:
        """返回完整下注序列（格式：层级-索引-金额）"""
        return [
            f"L{level + 1}-Pos{idx}:${bet}"
            for level, idx, bet in self.bet_history
        ]

    def get_level_sequences(self) -> dict:
        """返回每层的完整下注序列"""
        sequences = {0: [], 1: [], 2: []}
        for level, idx, bet in self.bet_history:
            sequences[level].append(bet)
        return sequences

    def visualize_sequence(self):
        """可视化下注序列"""
        if not self.bet_history:
            print("暂无下注记录")
            return

        print("\n" + "=" * 50)
        print("楼梯缆下注序列追踪:")
        print("=" * 50)
        print(f"当前层级: L{self.current_level + 1}")
        print(f"层级索引: L1={self.level_index[0]}, L2={self.level_index[1]}, L3={self.level_index[2]}")

        # 打印每层状态
        level_names = ["安全层", "平衡层", "进取层"]
        for i, level in enumerate(self.base_levels):
            marker = "▶" if i == self.current_level else " "
            idx = self.level_index[i]
            print(f"{marker} {level_names[i]}: {level} (当前: {level[idx]})")

        # 打印历史序列
        print("\n下注历史:")
        for i, (level, idx, bet) in enumerate(self.bet_history):
            print(f"第{i + 1}局: L{level + 1}-Pos{idx} → ${bet}")


# 模拟测试
if __name__ == "__main__":
    # 初始化三层基码系统
    base_levels = [
        [1, 2, 3, 4, 5],  # 安全层：温和递增
        [2, 4, 6, 8, 10],  # 平衡层：中等风险
        [3, 6, 9, 12, 15]  # 进取层：高风险
    ]

    betting_system = StaircaseBettingSystem(base_levels)
    # 胜负序列：True=赢，False=输
    results = [True, False, True, False, False, True, True, False, False, False]

    print("初始状态:")
    status = betting_system.get_status()
    print(f"当前层级: L{status['current_level'] + 1}")
    print(f"安全层基码: {base_levels[0]} (当前: {status['level1']})")
    print(f"平衡层基码: {base_levels[1]} (当前: {status['level2']})")
    print(f"进取层基码: {base_levels[2]} (当前: {status['level3']})")

    # 模拟投注过程
    for i, win in enumerate(results):
        bet = betting_system.get_bet()
        betting_system.update(win)
        print(f"\n第{i + 1}局: {'赢' if win else '输'} → 下注${bet}")

        # 每3局显示一次详细状态
        if (i + 1) % 3 == 0 or i == len(results) - 1:
            status = betting_system.get_status()
            print(f"  当前层级: L{status['current_level'] + 1}")
            print(
                f"  索引位置: L1={status['level_index'][0]}, L2={status['level_index'][1]}, L3={status['level_index'][2]}")

    # 显示完整下注序列
    betting_system.visualize_sequence()

    # 获取每层独立序列
    level_sequences = betting_system.get_level_sequences()
    print("\n分层下注序列:")
    print(f"安全层序列: {level_sequences[0]}")
    print(f"平衡层序列: {level_sequences[1]}")
    print(f"进取层序列: {level_sequences[2]}") 