def is_even(n):
   return n%2 == 0 

import datetime
import random
from datetime import date

workout = ["深蹲", "俯卧撑", "平板支撑", "开合跳", "波比跳"]
def random_workout(n=3) :
   return random.choices(workout ,k=n)

print("今日随机运动：", random_workout())

print("日期：",date.today().isoformat())
