from allpairspy import AllPairs
from zhipuai import ZhipuAI
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

  # ===== 填入你的 API Key =====
client = ZhipuAI(api_key="8daa65d1f4bc426592bc12e7dd6813cf.4MO4h9sG2BflGh9b")


  # ===== 用 AI 生成预期结果 =====
def get_expected_result(delay, mode, trigger, pre_action):
    prompt = f"""
  你是一个专业的软件测试工程师。
  针对 Snipping Tool 延迟截图功能，给出以下场景的预期结果，要求简洁，不超过30个字：
  - 延迟时间：{delay}
  - 截图模式：{mode}
  - 触发方式：{trigger}
  - 截图前操作：{pre_action}
  只输出预期结果，不要多余的解释。
  """
    response = client.chat.completions.create(
        model="glm-4-flash",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()


  # ===== 正交法参数 =====
parameters = [
    ["无延迟", "3秒延迟", "5秒延迟", "10秒延迟"],  # 延迟时间
    ["矩形截图", "窗口截图", "全屏截图", "手绘截图"],  # 截图模式
    ["快捷键触发", "按钮点击"],                        # 触发方式
    ["无操作", "切换窗口", "移动鼠标"],                # 截图前操作
]

parameter_names = ["延迟时间", "截图模式", "触发方式", "截图前操作"]

  # ===== 生成正交用例 =====
print("⏳ 正在用正交法生成测试用例组合...")
pairs = list(AllPairs(parameters))
print(f"✅ 正交法共生成 {len(pairs)} 条用例（原始全组合需要 {4*4*2*3} 条）")

  # ===== 创建 Excel =====
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "延迟截图正交测试用例"

  # 样式
header_fill = PatternFill(start_color="2F4F7F", end_color="2F4F7F", fill_type="solid")
header_font = Font(color="FFFFFF", bold=True, size=11)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)
left = Alignment(horizontal="left", vertical="center", wrap_text=True)
thin = Side(style="thin", color="AAAAAA")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

row_colors = ["DDEEFF", "FFEEDD"]

  # 表头
headers = ["用例ID", "延迟时间", "截图模式", "触发方式", "截图前操作", "预期结果", "测试结果", "备注"]
for col, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = center
    cell.border = border

  # ===== 写入数据 =====
for i, pair in enumerate(pairs):
    row = i + 2
    delay, mode, trigger, pre_action = pair

    print(f"⏳ 正在生成第 {i+1}/{len(pairs)} 条用例的预期结果...")
    expected = get_expected_result(delay, mode, trigger, pre_action)

    fill = PatternFill(
        start_color=row_colors[i % 2],
        end_color=row_colors[i % 2],
        fill_type="solid"
     )

    data = [f"DT-{str(i+1).zfill(3)}", delay, mode, trigger, pre_action, expected, "", ""]
    for col, value in enumerate(data, 1):
        cell = ws.cell(row=row, column=col, value=value)
        cell.fill = fill
        cell.border = border
        cell.alignment = center if col in [1, 2, 3, 4, 5, 7] else left

  # ===== 列宽 =====
col_widths = [10, 12, 12, 12, 14, 40, 12, 15]
for i, width in enumerate(col_widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = width

  # 冻结首行
ws.freeze_panes = "A2"

  # ===== 保存 =====
output_path = r"C:\Users\静\Desktop\工作簿2.xlsx"
wb.save(output_path)
print(f"\n🎉 完成！文件已保存到：{output_path}")
print(f"📊 共 {len(pairs)} 条正交测试用例（节省了 {4*4*2*3 - len(pairs)} 条）")