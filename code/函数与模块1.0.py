import math
import random
from datetime import date

workout = ["深蹲", "俯卧撑", "平板支撑", "开合跳", "波比跳"]
def calc_bmi(weight_kg, height_m) :
    return weight_kg / (height_m**2)

def calc_calories(gender,weight_kg,height_cm,age,active= 1.2):
    if gender == "男" :
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else :
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    return bmr*active

def random_workout(n=3) :
    return random.sample(workout, n)

a = float(input("请输入你的体重(kg)："))
b = float(input("请输入你的身高(m)："))
c = input("请输入你的性别（男/女）：")
d = int(input("请输入你的年龄："))

BMI = calc_bmi(a, b)
KCAL = calc_calories(c, a, b * 100, d)   # 注意：这里改成 b * 100
print(f"你的BMI为：{BMI}")
print(f"你的卡路里为{KCAL}焦耳")
print("今日训练：", random_workout())
print("日期：", date.today().isoformat())