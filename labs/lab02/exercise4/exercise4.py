
def check_collision(x1,y1,w1,h1,x2,y2,w2,h2):
    if (x1 + w1 < x2) or (x1 > x2 + w2) or (y1 + h1 <y2):
        return False
    else:
        return True

print(check_collision(0,0,10,10,5,5,10,10))
print(check_collision(0,0,10,10,20,20,10,10))