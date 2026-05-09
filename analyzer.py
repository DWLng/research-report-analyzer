#!/usr/bin/env python3
"""
research-report-analyzer - 券商研报深度分析脚本
基于六段式分析框架提供研报分析方法论
"""

import sys
import json
from typing import Dict, List, Optional, Any


class ResearchReportAnalyzer:
    """券商研报深度分析器"""

    # 宏观情景定义
    MACRO_SCENARIOS = {
        "乐观": {"GDP增速": ">5.5%", "货币政策": "宽松", "财政政策": "积极"},
        "中性": {"GDP增速": "4.5%-5.5%", "货币政策": "稳健", "财政政策": "中性"},
        "悲观": {"GDP增速": "<4.5%", "货币政策": "紧缩", "财政政策": "保守"}
    }

    # 行业生命周期渗透率阈值
    LIFECYCLE_STAGES = {
        "导入期": {"渗透率": "<10%", "增速": "<10%"},
        "成长期": {"渗透率": "10%-40%", "增速": "10%-30%"},
        "成长后期": {"渗透率": "40%-50%", "增速": "5%-10%"},
        "成熟期": {"渗透率": ">50%", "增速": "<5%"},
        "衰退期": {"渗透率": "持续下降", "增速": "负增长"}
    }

    # 护城河评分维度
    MOAT_DIMENSIONS = [
        "品牌护城河", "成本护城河", "网络效应",
        "转换成本", "牌照壁垒", "技术壁垒"
    ]

    # 财务造假红旗指标
    RED_FLAGS = [
        "利润与现金流长期背离",
        "应收账款异常增长",
        "存货异常增长",
        "毛利率异常波动",
        "固定资产增长率异常",
        "频繁更换会计师事务所",
        "高管/大股东频繁减持",
        "审计意见非标",
        "费用率与营收反向变动",
        "关联交易占比过高"
    ]

    # 估值方法适用场景
    VALUATION_METHODS = {
        "PE": {"适用": "盈利稳定、成熟期公司", "不适用": "亏损、强周期、导入期"},
        "PB": {"适用": "重资产、金融、周期底部", "不适用": "轻资产、科技公司"},
        "PS": {"适用": "成长期、尚未盈利", "不适用": "成熟期、收入质量差异大"},
        "DCF": {"适用": "现金流可预测、成熟期", "不适用": "早期公司、高不确定性"},
        "PEG": {"适用": "高成长公司", "不适用": "低增长、负增长"},
        "EV/EBITDA": {"适用": "资本结构差异大、重折旧", "不适用": "银行"},
        "rNPV": {"适用": "创新药/研发型公司", "不适用": "已有成熟产品公司"}
    }

    def __init__(self):
        """初始化分析器"""
        pass

    def analyze_macro(self, stage: str = "中性") -> Dict[str, Any]:
        """分析宏观环境"""
        return {
            "阶段": stage,
            "情景设定": self.MACRO_SCENARIOS.get(stage, self.MACRO_SCENARIOS["中性"]),
            "分析要点": [
                "设定三种宏观情景（乐观/中性/悲观）",
                "评估行业对宏观因子的敏感度",
                "分离公司Alpha与宏观Beta",
                "宏观分析权重控制在10-15%"
            ]
        }

    def analyze_lifecycle(self, penetration_rate: float, growth_rate: float) -> str:
        """判断行业生命周期阶段"""
        if penetration_rate < 10 and growth_rate < 10:
            return "导入期"
        elif 10 <= penetration_rate <= 40 and growth_rate >= 10:
            return "成长期"
        elif 40 < penetration_rate <= 50 and 5 <= growth_rate <= 10:
            return "成长后期"
        elif penetration_rate > 50 and growth_rate < 5:
            return "成熟期"
        else:
            return "衰退期"

    def analyze_porters_five_forces(self, scores: Dict[str, int]) -> Dict[str, Any]:
        """波特五力分析"""
        total_score = sum(scores.values())
        return {
            "各项得分": scores,
            "总分": total_score,
            "解读": "总分越高，行业竞争越激烈，盈利空间越小"
        }

    def analyze_moat(self, scores: Dict[str, int]) -> Dict[str, Any]:
        """护城河分析"""
        total = sum(scores.values())
        if total >= 25:
            level = "宽阔护城河"
        elif total >= 15:
            level = "中等护城河"
        else:
            level = "护城河薄弱"

        return {
            "各项得分": scores,
            "总分": f"{total}/30",
            "护城河等级": level
        }

    def analyze_dupont(self, roe: float, profit_margin: float,
                      asset_turnover: float, equity_multiplier: float) -> Dict[str, Any]:
        """杜邦分析"""
        return {
            "ROE分解": {
                "净利润率": profit_margin,
                "总资产周转率": asset_turnover,
                "权益乘数": equity_multiplier
            },
            "计算验证": f"ROE = {profit_margin} × {asset_turnover} × {equity_multiplier} = {roe:.2%}",
            "驱动类型": self._identify_roe_driver(profit_margin, asset_turnover, equity_multiplier)
        }

    def _identify_roe_driver(self, profit_margin: float,
                             asset_turnover: float, equity_multiplier: float) -> str:
        """识别ROE驱动因素"""
        if profit_margin > 0.2:
            return "高利润率模式（茅台模式）"
        elif asset_turnover > 1.5:
            return "高周转率模式（零售模式）"
        elif equity_multiplier > 3:
            return "高杠杆模式（银行模式）"
        else:
            return "混合模式"

    def analyze_cash_flow(self, cfo_to_netprofit: float) -> Dict[str, Any]:
        """现金流分析"""
        if cfo_to_netprofit > 0.8:
            quality = "优质型"
            risk = "低"
        elif cfo_to_netprofit > 0:
            quality = "成长型"
            risk = "中"
        else:
            quality = "风险型"
            risk = "高"

        return {
            "经营性现金流/净利润": f"{cfo_to_netprofit:.1%}",
            "现金流类型": quality,
            "风险等级": risk
        }

    def check_red_flags(self, flags: List[str]) -> Dict[str, Any]:
        """检查红旗指标"""
        triggered = [f for f in flags if f in self.RED_FLAGS]
        return {
            "触发指标数": len(triggered),
            "触发列表": triggered,
            "风险评估": "高" if len(triggered) >= 3 else "中" if len(triggered) >= 1 else "低"
        }

    def select_valuation_methods(self, stage: str, has_profit: bool,
                               has_cash_flow: bool, is_asset_heavy: bool) -> List[str]:
        """选择估值方法"""
        methods = []

        if has_profit:
            if has_cash_flow:
                methods.extend(["DCF", "PE"])
            else:
                methods.extend(["PE", "EV/EBITDA"])
        else:
            if is_asset_heavy:
                methods.extend(["PB", "PS"])
            else:
                methods.extend(["PS", "EV/Sales"])

        if stage == "成长期":
            methods.append("PEG")
        elif stage == "导入期" or "创新药" in stage:
            methods.append("rNPV")

        if is_asset_heavy:
            methods.insert(0, "PB")

        return list(dict.fromkeys(methods))  # 去重保持顺序

    def analyze_rating(self, target_price: float, current_price: float,
                      rating: str) -> Dict[str, Any]:
        """评级与目标价分析"""
        expected_return = (target_price - current_price) / current_price

        return {
            "当前价": current_price,
            "目标价": target_price,
            "预期涨幅": f"{expected_return:.1%}",
            "原始评级": rating,
            "评级校准": self._calibrate_rating(expected_return, rating)
        }

    def _calibrate_rating(self, expected_return: float, original_rating: str) -> str:
        """校准评级"""
        if expected_return > 0.2:
            return "买入（已校准）"
        elif expected_return > 0.05:
            return "增持（已校准）"
        elif expected_return > -0.05:
            return "中性（已校准）"
        else:
            return "减持/卖出（已校准）"

    def generate_report_template(self, company_name: str,
                                 stock_code: str) -> str:
        """生成分析报告模板"""
        return f"""# {company_name}（{stock_code}）深度分析报告

## 执行摘要
- 投资评级：[买入/增持/中性/减持/卖出]
- 目标价：[XX元]（当前价[XX元]，预期涨幅[XX]%）
- 核心逻辑：（一句话概括投资逻辑，限100字）
- 关键风险：（列举3个最主要风险）

## 一、宏观环境分析
### 1.1 宏观情景设定
### 1.2 宏观对目标行业的影响
### 1.3 宏观对公司Alpha的影响

## 二、行业分析
### 2.1 行业生命周期判断
### 2.2 竞争格局（波特五力）
### 2.3 产业链分析
### 2.4 行业特殊指标

## 三、公司竞争力分析
### 3.1 商业模式画布
### 3.2 护城河评估
### 3.3 管理层评估
### 3.4 公司治理

## 四、财务分析
### 4.1 杜邦分析
### 4.2 现金流分析
### 4.3 财务红旗检查
### 4.4 同业对比

## 五、估值分析
### 5.1 估值方法选择
### 5.2 DCF估值（如适用）
### 5.3 相对估值
### 5.4 估值交叉验证

## 六、盈利预测与评级
### 6.1 盈利预测
### 6.2 评级与目标价
### 6.3 预测修正追踪

## 七、风险提示
## 八、ESG评估（可选）
"""


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python analyzer.py <公司名称> [股票代码]")
        print("示例: python analyzer.py 贵州茅台 600519")
        print("\n可用命令:")
        print("  python analyzer.py <公司> <代码>  - 生成分析模板")
        print("  python analyzer.py --methods <阶段> - 推荐估值方法")
        print("  python analyzer.py --lifecycle <渗透率> <增速> - 判断生命周期")
        sys.exit(1)

    analyzer = ResearchReportAnalyzer()

    if sys.argv[1] == "--methods" and len(sys.argv) >= 3:
        stage = sys.argv[2]
        methods = analyzer.select_valuation_methods(stage, True, True, False)
        print(f"阶段: {stage}")
        print(f"推荐估值方法: {', '.join(methods)}")

    elif sys.argv[1] == "--lifecycle" and len(sys.argv) >= 4:
        penetration = float(sys.argv[2])
        growth = float(sys.argv[3])
        stage = analyzer.analyze_lifecycle(penetration, growth)
        print(f"渗透率: {penetration}%, 增速: {growth}%")
        print(f"生命周期阶段: {stage}")

    elif sys.argv[1] == "--template":
        company = sys.argv[2] if len(sys.argv) >= 3 else "公司"
        code = sys.argv[3] if len(sys.argv) >= 4 else "代码"
        print(analyzer.generate_report_template(company, code))

    else:
        company = sys.argv[1]
        code = sys.argv[2] if len(sys.argv) >= 3 else "代码"
        print(analyzer.generate_report_template(company, code))


if __name__ == "__main__":
    main()
