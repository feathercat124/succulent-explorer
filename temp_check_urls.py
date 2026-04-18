import requests
urls = [
    'https://upload.wikimedia.org/wikipedia/commons/2/24/Schlumbergera_russelliana_%28Epiphyllum_russellianum%29_Bot._Mag._66._3717._1839.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/2/2d/Kalanchoe_tomentosa.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/8/81/Sedum_album_flowers.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/f/f7/Agave_americana.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/c/ca/Sempervirum_tectorum1.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/5/5a/Lithops_lesliei_1.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/8/8c/Lithops_lesliei_2.jpg',
    'https://upload.wikimedia.org/wikipedia/commons/4/45/Lithops_karasmontana_1.JPG',
    'https://upload.wikimedia.org/wikipedia/commons/0/0a/Lithops_lesliei_3.jpg',
]
for url in urls:
    try:
        r = requests.head(url, allow_redirects=True, timeout=10)
        print(url, r.status_code, r.headers.get('content-type'))
    except Exception as e:
        print(url, 'ERROR', e)
