import os
import time

from lootpool import create_pool, draw, get_total


pool = create_pool()

total_draw = 0

history = []



def clear():

    os.system(
        "cls" if os.name == "nt" else "clear"
    )



def show_menu():

    clear()


    print("╔══════════════════════════════════════════════╗")
    print("║            法芙娜的秘密寶箱                 ║")
    print("╠══════════════════════════════════════════════╣")
    print(f"║ 剩餘：{get_total(pool):<3} / 500                             ║")
    print(f"║ 已抽：{total_draw:<3}                                    ║")
    print("╚══════════════════════════════════════════════╝")


    print()


    print("╔══════════════════════════════════════════════╗")
    print("║                剩餘獎池                      ║")
    print("╠══════════════════════════════════════════════╣")


    for item,data in pool.items():

        name = item

        remain = data["remain"]

        total = data["total"]


        print(
            f"║ {name:<25} {remain:>3}/{total:<3}          ║"
        )


    print("╚══════════════════════════════════════════════╝")


    print()


    print("╔══════════════════════════════════════════════╗")
    print("║ 1.【單抽】                                   ║")
    print("║ 2.【十連】                                   ║")
    print("║ 3.【百連】                                   ║")
    print("║ 4.【查看中獎紀錄】                           ║")
    print("║ 5.【重置獎池】                               ║")
    print("║ 0.【離開】                                   ║")
    print("╚══════════════════════════════════════════════╝")





def lottery(amount):

    global total_draw


    clear()


    print("抽獎中...\n")

    time.sleep(0.5)


    for i in range(amount):


        if get_total(pool) <= 0:

            print("獎池已空")

            break



        item = draw(pool)


        total_draw += 1


        history.insert(
            0,
            item
        )


        print(
            f"{i+1}. {item}"
        )


        time.sleep(0.05)



    print()

    print(
        "剩餘:",
        get_total(pool),
        "/500"
    )


    input(
        "\nEnter返回"
    )





def show_history():

    clear()

    print("========== 中獎紀錄 ==========\n")


    if len(history)==0:

        print("目前沒有紀錄")


    else:

        for i,item in enumerate(history,1):

            print(
                f"{i}. {item}"
            )


    input(
        "\nEnter返回"
    )





def reset():

    global pool

    global total_draw

    global history


    pool=create_pool()

    total_draw=0

    history=[]


    print(
        "\n獎池已重新建立！"
    )


    time.sleep(2)





while True:


    show_menu()


    choice=input(
        "\n請選擇:"
    )



    if choice=="1":

        lottery(1)


    elif choice=="2":

        lottery(10)


    elif choice=="3":

        lottery(100)


    elif choice=="4":

        show_history()


    elif choice=="5":

        reset()


    elif choice=="0":

        break