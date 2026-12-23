limit = 10

while True:
    user_input = input("请输入右边界坐标（整数，输入 q 退出）：")

    if user_input == "q":
        break

    try:
        right_edge = int(user_input)
    except ValueError:
        print("请输入整数，例如 10。")
    else:
        if right_edge <= limit:
            print("通过")
        else:
            print("越界")