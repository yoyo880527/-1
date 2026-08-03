import random



def create_pool():

    pool = {


        "+9 穆寧的紋章包裹（綁定）":
        {
            "total":1,
            "remain":1,
            "chance":0.01
        },


        "+9 哈提的紋章包裹（已綁定）":
        {
            "total":1,
            "remain":1,
            "chance":0.03
        },


        "+9 斯科爾的紋章包裹（綁定）":
        {
            "total":1,
            "remain":1,
            "chance":0.03
        },


        "+7 穆寧的紋章包裹（已綁定）":
        {
            "total":6,
            "remain":6,
            "chance":1.0
        },


        "+7 哈提的紋章包裹（已綁定）":
        {
            "total":12,
            "remain":12,
            "chance":2.0
        },


        "+7 斯科爾的紋章包裹（已綁定）":
        {
            "total":12,
            "remain":12,
            "chance":2.0
        },


        "+6 斯科爾的紋章包裹（綁定）":
        {
            "total":20,
            "remain":20,
            "chance":5.1
        },


        "+6 穆寧的紋章包裹（綁定）":
        {
            "total":18,
            "remain":18,
            "chance":4.0
        },


        "+6 哈提的紋章包裹（綁定）":
        {
            "total":20,
            "remain":20,
            "chance":5.1
        },


        "紋章 x11 選擇寶箱 II（綁定）":
        {
            "total":60,
            "remain":60,
            "chance":9.0
        },


        "+5 穆寧的紋章包裹（綁定）":
        {
            "total":40,
            "remain":40,
            "chance":9.9
        },


        "+5 斯科爾的紋章包裹（綁定）":
        {
            "total":45,
            "remain":45,
            "chance":10.0
        },


        "+5 哈提的紋章包裹（綁定）":
        {
            "total":45,
            "remain":45,
            "chance":10.0
        },


        "精選箱 II（已裝訂）":
        {
            "total":85,
            "remain":85,
            "chance":16.83
        },


        "選項附魔捲軸（綁定）":
        {
            "total":134,
            "remain":134,
            "chance":25.0
        }

    }


    return pool






def draw(pool):


    items = []

    weights = []



    for item,data in pool.items():


        if data["remain"] > 0:

            items.append(item)

            weights.append(
                data["chance"]
            )



    if len(items)==0:

        return "獎池已空"



    result = random.choices(
        items,
        weights=weights,
        k=1
    )[0]



    pool[result]["remain"] -= 1



    return result






def get_total(pool):


    total = 0


    for item,data in pool.items():

        total += data["remain"]


    return total