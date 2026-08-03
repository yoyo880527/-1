from flask import Flask, render_template_string, request
from lootpool import create_pool, draw, get_total


app = Flask(__name__)


pool = create_pool()

total = 0

history = []



def get_pool_count():

    result = {}

    for item, data in pool.items():

        result[item] = {
            "remain": data["remain"],
            "total": data["total"]
        }

    return result



def get_max_pool():

    total = 0

    for item, data in pool.items():

        total += data["total"]

    return total





html = """

<!DOCTYPE html>

<html>

<head>

<meta charset="utf-8">

<title>法芙娜的秘密寶箱</title>


<style>


body{

background:#222;

color:white;

font-family:"Microsoft JhengHei";

text-align:center;

}


button{

font-size:22px;

padding:12px 25px;

margin:8px;

cursor:pointer;

}


table{

margin:20px auto;

border-collapse:collapse;

width:850px;

}


td,th{

border:1px solid #777;

padding:8px;

}


.box{

background:#333;

padding:20px;

margin:20px auto;

border-radius:10px;

width:90%;

}


.result{

color:#ffd700;

font-size:18px;

line-height:1.8;

min-height:40px;

}



.small{

font-size:18px;

}


</style>


</head>



<body>



<h1>
🐉 法芙娜的秘密寶箱
</h1>





<!-- 獎池最上方 -->


<div class="box">


<h2>
📦 剩餘獎池 {{remain}} / {{max_pool}}
</h2>



<table>


<tr>

<th>
物品
</th>


<th>
剩餘 / 總數
</th>


</tr>



{% for item,data in items.items() %}


<tr>


<td>
{{item}}
</td>


<td>
{{data.remain}} / {{data.total}}
</td>


</tr>


{% endfor %}



</table>



</div>







<!-- 抽獎區 -->


<div class="box">


<h2>

目前已抽：{{total}}

</h2>



<form method="post">


<button name="action" value="1">
單抽
</button>


<button name="action" value="10">
十連
</button>


<button name="action" value="100">
百連
</button>


<button name="action" value="reset">
重置獎池
</button>


</form>



</div>







<!-- 抽獎結果 -->


<div class="result">


{{result|safe}}


</div>







<h2>
🎁 最近中獎紀錄
</h2>



<table>


<tr>

<th>
次數
</th>


<th>
獲得物品
</th>


</tr>



{% for i,item in history %}


<tr>

<td>
{{i}}
</td>


<td>
{{item}}
</td>


</tr>


{% endfor %}



</table>





</body>


</html>

"""







@app.route("/", methods=["GET","POST"])

def index():

    global pool

    global total

    global history



    result = ""



    if request.method == "POST":



        action = request.form["action"]



        if action == "reset":


            pool = create_pool()

            total = 0

            history = []


            result = "🎉 獎池已重新建立！"



        else:


            amount = int(action)

            result_list = []



            for i in range(amount):


                if get_total(pool) <= 0:


                    result_list.append(
                        "❌ 獎池已空"
                    )

                    break



                item = draw(pool)



                total += 1



                history.insert(
                    0,
                    item
                )


                result_list.append(
                    item
                )



            result = "<br>".join(result_list)





    record = []



    for i,item in enumerate(history[:50],1):

        record.append(
            (i,item)
        )




    return render_template_string(

        html,

        remain=get_total(pool),

        max_pool=get_max_pool(),

        total=total,

        result=result,

        history=record,

        items=get_pool_count()

    )






import os

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))

)
