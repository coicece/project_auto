import json
import jsonpath
import requests
url='http://154.12.20.250:5000/user_services/login'
data={
    "password": "password123",
    "username": "user1"
}
res=requests.post(url=url,json=data)
# print(res.status_code)
assert 404!=res.status_code
print(type(res.json()))
print(res.json())
url2='http://154.12.20.250:5000/product_services/products'
headers={
    "Authorization":res.json()['token']
}
res1=requests.get(url=url2,headers=headers)
print(res1.json())
# print(type(res1))
#
# print(type(res1['products']))
#构造jsonpath函数
def get_value(res,key):
    values=jsonpath.jsonpath(res,f'$..{key}')
    if type(values)==bool:
        return values
    else:
        if len(values)==1:
            return values[0]
        else:
            return values
# print(type(get_value(res1.json(),'id')))
# print(res1.json())
print(get_value(res1.json(),'id'))
#json.dumps()方法，将普通数据转换成json格式
a={
    'a':123,
    'b':'郎贝贝'
}
a1=json.dumps(a,ensure_ascii=False)
# print(a1)
# print(type(a1))
#loads方法正好和dumps相反,类似于res.json()方法
a2=json.loads(a1)
# print(a2)
# print(type(a2))
# 涉及到文件级别的转换而不是数据则是用dump()和load()方法，不加s即可，并且自动保存
