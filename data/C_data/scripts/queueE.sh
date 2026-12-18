python3 run2.py col gallai 13 60 no "[(0,0),(1,0),(0,3)]"
python3 run2.py col gallai 15,16,17,18 100 no "[(0,0),(1,0),(0,4)]"
python3 run2.py col gallai 19,20,21,22 100 no "[(0,0),(1,0),(0,5)]"
python3 run2.py col gallai 23,24,25,26 100 no "[(0,0),(1,0),(0,6)]"
timeout 150 python3 tcol.py 10
timeout 150 python3 tcol.py 12
timeout 150 python3 tcol.py 14
