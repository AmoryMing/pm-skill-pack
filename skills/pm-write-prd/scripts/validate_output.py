#!/usr/bin/env python3
"""需求文档质量自检脚本

用法: python3 validate_output.py <requirement.md>
返回: 检查结果列表，不通过项标红
"""

import sys
import re
from pathlib import Path


def check(name, passed, detail=''):
    status = 'PASS' if passed else 'FAIL'
    marker = '  ' if passed else '!!'
    msg = f'{marker} [{status}] {name}'
    if detail:
        msg += f' -- {detail}'
    return msg, passed


def validate(md_path):
    text = Path(md_path).read_text(encoding='utf-8')
    lines = text.split('\n')
    results = []
    all_pass = True

    # 1. 三部分结构检查
    has_background = bool(re.search(r'##\s*一、|##\s*背景', text))
    has_requirement = bool(re.search(r'##\s*二、|##\s*本次需求', text))
    has_suggestion = bool(re.search(r'##\s*三、|##\s*优化建议', text))

    msg, ok = check('三部分结构: 背景与问题', has_background)
    results.append(msg); all_pass &= ok
    msg, ok = check('三部分结构: 本次需求', has_requirement)
    results.append(msg); all_pass &= ok
    msg, ok = check('三部分结构: 优化建议', has_suggestion)
    results.append(msg); all_pass &= ok

    # 2. 测试用例检查
    has_test_cases = bool(re.search(r'用例\s*\d|测试用例|场景\s*\d|验收标准|期望效果', text))
    has_expected_answer = text.count('```') >= 2  # 至少有一个代码块作为期望回答
    msg, ok = check('有测试用例', has_test_cases)
    results.append(msg); all_pass &= ok
    msg, ok = check('测试用例含期望回答文本(代码块)', has_expected_answer)
    results.append(msg); all_pass &= ok

    # 3. 禁止项检查
    # 推断写成事实 -- 检查是否有未标注的断言
    tech_route_patterns = [
        r'意图识别.*接口调用.*结果展示',
        r'前端需要做的.*步',
        r'Step\s*\d.*实现',
    ]
    has_tech_route = any(re.search(p, text) for p in tech_route_patterns)
    msg, ok = check('无技术路线', not has_tech_route,
                    '发现技术路线描述' if has_tech_route else '')
    results.append(msg); all_pass &= ok

    algo_patterns = [r'编辑距离', r'Levenshtein', r'余弦相似度', r'TF-IDF', r'正则匹配']
    has_algo = any(re.search(p, text) for p in algo_patterns)
    msg, ok = check('无算法方案', not has_algo,
                    '发现算法方案描述' if has_algo else '')
    results.append(msg); all_pass &= ok

    # 竞品混入检查
    competitor_section = bool(re.search(r'##.*竞品对标|##.*竞品分析|##.*四、.*竞品', text))
    msg, ok = check('竞品未混入需求文档', not competitor_section,
                    '发现竞品对标章节，应拆成独立报告' if competitor_section else '')
    results.append(msg); all_pass &= ok

    # 100% 失败率检查
    has_misleading_stat = bool(re.search(r'100%.*失败率|100%.*错误拒绝率', text))
    msg, ok = check('无误导性全量统计', not has_misleading_stat,
                    '发现"100%失败率"，应标注为筛选样本' if has_misleading_stat else '')
    results.append(msg); all_pass &= ok

    # 4. 附件分离检查
    has_attachments = bool(re.search(r'##\s*四、.*附件|##.*附件', text))
    msg, ok = check('有附件章节', has_attachments)
    results.append(msg); all_pass &= ok

    # 5. 反例检查
    has_intercept = bool(re.search(r'拦截|反例|不应处理|身份证', text))
    msg, ok = check('有反例/拦截场景', has_intercept,
                    '' if has_intercept else '缺少反例用例（该拦截的输入）')
    results.append(msg); all_pass &= ok

    # Output
    print(f'\n===== 需求文档质量自检: {md_path} =====\n')
    for r in results:
        print(r)
    print(f'\n{"ALL PASS" if all_pass else "HAS FAILURES -- 请修正后重新检查"}')
    print('=' * 50)

    return 0 if all_pass else 1


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python3 validate_output.py <requirement.md>')
        sys.exit(1)
    sys.exit(validate(sys.argv[1]))
