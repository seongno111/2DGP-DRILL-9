# 게임내의 객체들의 생성과 소멸을 관리하는 모듈입니다.

# world[0]에는 0번 layer world[1]에는 1번 layer
world = [[],[],[]] # 게임내의 모든 객체를 담는 리스트

def add_object(o, depth): # 게임내의 객체를 추가
    world[depth].append(o)

def add_objects(ol, depth = 0):
    world[depth]+=ol

# 게임 월드내 모든 객체들을 업데이트
def update():
    for layer in world:
        for o in layer:
            o.update()

# 게임 월드내 모든 객체들을 렌더링
def render():
    for layer in world:
        for o in layer:
            o.draw()

def remove_object(o):# 게임내의 객체를 제거
    for layer in world:
        if o in layer:
            layer.remove(o)
            return
    raise Exception("월드에 존재하지 않는 객체를 삭제하려고 합니다.")


