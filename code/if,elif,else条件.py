a = int(input("请输入你的成绩："))

if a > 95:
    print("优秀")
elif a >= 85:
    print("良好")
elif a >= 75:
    print("一般")
elif a >= 60:
    print("要加油！差点不及格！！！")
else:
    print("不及格！！！准备补考。")