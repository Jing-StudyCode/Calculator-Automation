import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

# 测试用例数据
test_cases = [
    # 矩形截图
    ("ST-001", "矩形截图", "正常矩形截图", "打开 Snipping Tool", "1.选择矩形模式 2.拖拽选择区域 3.松开鼠标", "截图成功，内容与选择区域一致", "P0"),
    ("ST-002", "矩形截图", "最小区域截图", "打开 Snipping Tool", "拖拽选择 1x1 像素大小区域", "能截取极小区域，不崩溃", "P1"),
    ("ST-003", "矩形截图", "最大区域截图", "打开 Snipping Tool", "拖拽选择整个屏幕大小区域", "截图成功，内容完整", "P1"),
    ("ST-004", "矩形截图", "截图后取消", "已进入矩形截图模式", "拖拽后按 ESC 取消", "截图取消，返回初始状态", "P1"),
    ("ST-005", "矩形截图", "跨多显示器截图", "双屏环境", "拖拽区域跨越两个显示器", "截图内容包含两个屏幕区域", "P2"),
    ("ST-006", "矩形截图", "截取透明窗口", "桌面有透明/半透明窗口", "对透明区域进行矩形截图", "截图内容与屏幕显示一致", "P2"),
    ("ST-007", "矩形截图", "快速多次截图", "打开 Snipping Tool", "连续快速截图 5 次", "每次均截图成功，无卡顿崩溃", "P1"),
    ("ST-008", "矩形截图", "截图区域准确性", "桌面有明显参考物", "精确框选某个图标", "截图边界与拖拽区域完全吻合", "P0"),
    # 窗口截图
    ("ST-009", "窗口截图", "截取普通窗口", "打开记事本", "1.选择窗口模式 2.点击记事本窗口", "截图内容为完整记事本窗口，边界准确", "P0"),
    ("ST-010", "窗口截图", "截取最大化窗口", "窗口已最大化", "点击最大化的窗口", "截图成功，内容完整", "P1"),
    ("ST-011", "窗口截图", "截取最小化窗口", "窗口已最小化", "尝试点击最小化的窗口", "有合理提示或忽略最小化窗口", "P1"),
    ("ST-012", "窗口截图", "多窗口重叠截图", "多个窗口重叠", "点击被遮挡的窗口", "仅截取目标窗口，不含遮挡内容", "P1"),
    ("ST-013", "窗口截图", "截取 Snipping Tool 自身", "-", "尝试截取 Snipping Tool 窗口本身", "有合理处理，不崩溃", "P2"),
    ("ST-014", "窗口截图", "截取弹出对话框", "有弹窗出现", "点击弹出的对话框窗口", "能正确截取对话框内容", "P2"),
    ("ST-015", "窗口截图", "窗口截图边界准确性", "打开有明确边框的窗口", "截取该窗口", "截图边界与窗口边框完全吻合，无多余内容", "P0"),
    # 全屏截图
    ("ST-016", "全屏截图", "单屏全屏截图", "单显示器环境", "选择全屏模式，触发截图", "截取整个屏幕，内容完整准确", "P0"),
    ("ST-017", "全屏截图", "双屏全屏截图", "双显示器环境", "触发全屏截图", "截取所有显示器的完整内容", "P1"),
    ("ST-018", "全屏截图", "不同分辨率下全屏截图", "修改屏幕分辨率", "分别在不同分辨率下截图", "截图尺寸与当前分辨率一致", "P1"),
    ("ST-019", "全屏截图", "截图包含任务栏", "任务栏可见", "全屏截图", "任务栏内容包含在截图中", "P1"),
    ("ST-020", "全屏截图", "截图内容与屏幕一致性", "桌面有明显内容", "全屏截图后对比", "截图内容与实际屏幕完全一致，无变形", "P0"),
    # 手绘截图
    ("ST-021", "手绘截图", "正常手绘封闭图形", "进入手绘模式", "绘制一个封闭的不规则图形", "截取封闭区域内的内容", "P0"),
    ("ST-022", "手绘截图", "手绘未封闭图形", "进入手绘模式", "绘制一个未封闭的图形后松开鼠标", "自动封闭或有明确提示", "P1"),
    ("ST-023", "手绘截图", "手绘极小区域", "进入手绘模式", "绘制极小的圆圈", "能截取或给出合理提示，不崩溃", "P1"),
    ("ST-024", "手绘截图", "手绘复杂图形", "进入手绘模式", "绘制带有交叉的复杂路径", "有合理处理逻辑，不崩溃", "P2"),
    ("ST-025", "手绘截图", "手绘过程中取消", "正在绘制中", "绘制途中按 ESC", "取消截图，返回初始状态", "P1"),
    ("ST-026", "手绘截图", "手绘边界准确性", "进入手绘模式", "绘制圆形框选某图标", "截图内容与绘制区域吻合", "P0"),
    ("ST-027", "手绘截图", "手绘截图形状保留", "进入手绘模式", "绘制不规则形状截图", "截图结果为不规则形状，区域外透明或遮罩处理", "P1"),
    # 通用/边界
    ("ST-028", "通用/边界", "四种模式切换", "打开 Snipping Tool", "依次切换矩形→窗口→全屏→手绘", "每种模式切换正常，功能互不干扰", "P0"),
    ("ST-029", "通用/边界", "截图后立即切换模式", "完成一次截图", "截图后立刻切换到另一种模式", "切换正常，新截图不受上次影响", "P1"),
    ("ST-030", "通用/边界", "系统资源占用高时截图", "CPU/内存高负载", "在高负载下执行截图", "截图成功或给出明确错误提示，不崩溃", "P2"),
    ("ST-031", "通用/边界", "锁屏状态下截图", "触发截图后锁屏", "快捷键触发截图，期间锁屏", "锁屏后截图不包含锁屏前内容，安全处理", "P1"),
    ("ST-032", "通用/边界", "截图快捷键是否生效", "打开 Snipping Tool", "使用键盘快捷键触发各模式截图", "快捷键响应正确，对应模式被激活", "P0"),
    ("ST-033", "通用/边界", "截图结果保存格式", "完成任意截图", "检查截图默认格式及保存路径", "格式正确（PNG/JPG等），路径符合预期", "P1"),
]

# 创建工作簿
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Snipping Tool 测试用例"

# 样式定义
header_font = Font(name="微软雅黑", bold=True, color="FFFFFF", size=11)
cell_font = Font(name="微软雅黑", size=10)
header_fill = PatternFill(fill_type="solid", fgColor="2E75B6")
center_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_align = Alignment(horizontal="left", vertical="center", wrap_text=True)

# 优先级颜色
priority_colors = {
    "P0": "FF4C4C",  # 红色
    "P1": "FFA500",  # 橙色
    "P2": "70AD47",  # 绿色
}

# 模块颜色（隔行区分）
module_fills = {
    "矩形截图": "DEEAF1",
    "窗口截图": "E2EFDA",
    "全屏截图": "FFF2CC",
    "手绘截图": "FCE4D6",
    "通用/边界": "EAD1DC",
}

thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

# 写表头
headers = ["用例ID", "所属模块", "测试场景", "前置条件", "操作步骤", "预期结果", "优先级", "执行结果", "备注"]
col_widths = [10, 12, 20, 20, 35, 35, 8, 12, 15]

for col, (header, width) in enumerate(zip(headers, col_widths), start=1):
    cell = ws.cell(row=1, column=col, value=header)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_align
    cell.border = thin_border
    ws.column_dimensions[get_column_letter(col)].width = width

# 写数据
for row, tc in enumerate(test_cases, start=2):
    module = tc[1]
    row_fill = PatternFill(fill_type="solid", fgColor=module_fills.get(module, "FFFFFF"))

    for col, value in enumerate(tc, start=1):
        cell = ws.cell(row=row, column=col, value=value)
        cell.font = cell_font
        cell.fill = row_fill
        cell.border = thin_border
        cell.alignment = center_align if col in [1, 2, 7] else left_align

    # 优先级单元格特殊颜色
    priority = tc[6]
    p_cell = ws.cell(row=row, column=7)
    p_color = priority_colors.get(priority, "FFFFFF")
    p_cell.fill = PatternFill(fill_type="solid", fgColor=p_color)
    p_cell.font = Font(name="微软雅黑", bold=True, color="FFFFFF", size=10)

    # 执行结果和备注列留空
    for col in [8, 9]:
        cell = ws.cell(row=row, column=col)
        cell.fill = PatternFill(fill_type="solid", fgColor="FFFFFF")
        cell.border = thin_border

# 冻结首行
ws.freeze_panes = "A2"

# 设置行高
ws.row_dimensions[1].height = 22
for row in range(2, len(test_cases) + 2):
    ws.row_dimensions[row].height = 40

# 保存
save_path = r"C:\Users\静\Desktop\工作簿1.xlsx"
wb.save(save_path)
print(f"✅ 测试用例已生成：{save_path}")