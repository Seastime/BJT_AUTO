class BaccaratTumbler:
    """
    不倒翁缆法投注系统（三层基码序列版）
    核心机制：输时升级注码（负追），赢时降级注码（胜进），三局为一组自动重置
    """

    def __init__(self, base_levels: list, base_bet: int = 100):
        """
        初始化参数
        :param base_levels: 三层基码列表，示例:
            [[1, 2, 3],      # 安全层基码
             [2, 4, 6],      # 平衡层基码
             [3, 6, 9]]      # 进取层基码
        :param base_bet: 基础注码单位（最小下注额）
        """
        # 验证输入结构
        if len(base_levels) != 3 or not all(isinstance(level, list) and len(level) == 3 for level in base_levels):
            raise ValueError("必须提供三层基码列表，每层需包含3个数字")

        self.base_levels = base_levels
        self.base_bet = base_bet
        self.current_level = 0  # 当前层级（0=安全层, 1=平衡层, 2=进取层）
        self.step_index = 0  # 当前层内的步进索引（0/1/2）
        self.bet_history = []  # 下注历史记录（存储实际金额）
        self.round_counter = 0  # 局数计数器（每3局重置）

        # 三层资金池（保底/缓冲/增长）
        self.pools = {
            "base": base_bet * 50,
            "buffer": base_bet * 30,
            "growth": base_bet * 20
        }
        self.active_pool = "base"  # 当前激活资金池

    def get_bet_amount(self) -> int:
        """计算当前下注额并记录"""
        # 基码倍数 * 基础注额
        bet_multiplier = self.base_levels[self.current_level][self.step_index]
        current_bet = bet_multiplier * self.base_bet
        self.bet_history.append({
            "bet": current_bet,
            "level": self.current_level,
            "step": self.step_index,
            "pool": self.active_pool
        })
        return current_bet

    def update_state(self, win: bool):
        """根据胜负更新状态（核心逻辑）"""
        bet_amount = self.get_bet_amount()
        self.round_counter = (self.round_counter + 1) % 3  # 三局一组循环

        # 资金池更新
        if win:
            self.pools[self.active_pool] += bet_amount
            # 胜时降级：优先降层内索引，其次降层级[7,9](@ref)
            if self.step_index > 0:
                self.step_index -= 1
            elif self.current_level > 0:
                self.current_level -= 1
                self.step_index = 0
        else:
            self.pools[self.active_pool] -= bet_amount
            # 负时升级：优先升级层内索引，其次升层级[8](@ref)
            if self.step_index < 2:
                self.step_index += 1
            elif self.current_level < 2:
                self.current_level += 1
                self.step_index = 0

        # 每3局后重置到安全层起点（不倒翁核心机制）[7](@ref)
        if self.round_counter == 0:
            self.current_level = 0
            self.step_index = 0

        # 资金池动态调整（根据连赢/连输）
        if win:
            # 连胜2次升级资金池
            if self.bet_history[-2:].count(win) >= 2 and self.active_pool != "growth":
                self.active_pool = "buffer" if self.active_pool == "base" else "growth"
        else:
            # 连输2次降级资金池
            if self.bet_history[-2:].count(win) == 0 and self.active_pool != "base":
                self.active_pool = "buffer" if self.active_pool == "growth" else "base"

        # 熔断机制（任一池耗尽或连输5次）[9](@ref)
        if any(pool < self.base_bet for pool in self.pools.values()) or \
                (len(self.bet_history) >= 5 and all(not b['win'] for b in self.bet_history[-5:])):
            self._reset_system()

    def _reset_system(self):
        """系统重置（资金重组）"""
        total = sum(self.pools.values())
        self.pools = {
            "base": total * 0.5,
            "buffer": total * 0.3,
            "growth": total * 0.2
        }
        self.current_level = 0
        self.step_index = 0
        self.active_pool = "base"
        self.bet_history.append({"reset": True})  # 标记重置点

    def visualize_status(self):
        """可视化当前状态"""
        level_names = ["安全层", "平衡层", "进取层"]
        pool_names = {
            "base": "保底池",
            "buffer": "缓冲池",
            "growth": "增长池"
        }

        print(f"\n{'=' * 50}")
        print(f"当前状态: {level_names[self.current_level]}-位置{self.step_index + 1}")
        print(f"激活资金池: {pool_names[self.active_pool]}")
        print(f"基码倍数: {self.base_levels[self.current_level][self.step_index]}")
        print(f"实际注额: {self.get_bet_amount()}元")
        print(
            f"资金池状态: 保底={self.pools['base']:.0f} 缓冲={self.pools['buffer']:.0f} 增长={self.pools['growth']:.0f}")

        # 显示最近5局记录
        if self.bet_history:
            print("\n最近5局记录:")
            for i, record in enumerate(self.bet_history[-5:]):
                if 'reset' in record:
                    print(f"第{len(self.bet_history) - 5 + i + 1}局: 系统重置")
                else:
                    win_mark = "赢" if record.get('win') else "输"
                    print(
                        f"第{len(self.bet_history) - 5 + i + 1}局: {level_names[record['level']]}-{record['step'] + 1} → {record['bet']}元 ({win_mark})")


# 模拟测试
