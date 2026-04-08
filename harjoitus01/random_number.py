import random
#luodaan satunnainen luku väliltä 1-20'
#käytä random.randint() funktiota
#palauta radom_number muuttuja

min = 1
max = 20
def luo_satunnainen_luku():
     
     print ("Luodaan satunnainen luku väliltä 1-20...")
     radom_number = random.randint(min, max)    
     return radom_number



