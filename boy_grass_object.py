from pico2d import *
import random
#속성이 뭐고 행위가 먼지 적기
class Grass:
    #생성자 함수에서  초기화 수행
    def __init__(self):
        #grass 객체의 속성을 정의하고 초기화
        self.image = load_image('grass.png')
    pass

    def draw(self):
        self.image.draw(400,30)
        pass

    def update(self):
        pass


def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False




open_canvas()


class Boy:
    def __init__(self):
      self.image = load_image('run_animation.png')
      self.x = random.randint(100,700)
      self.frame = random.randint(0,7)
    def draw(self):
        self.image.clip_draw(self.frame*100,0,100,100,self.x,90)

    pass

    def update(self):
        self.x +=5
        self.frame = (self.frame +1) % 8
        pass

class Zombie:
    def __init__(self):
        self.x, self.y = 100,170
        self.frame = 0
        self.image = load_image('zombie_run_animation.png')

    def update(self):
        self.frame = (self.frame + 1) %10
        self.x += 5

    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width, 0, frame_width, frame_height, self.x,
                             self.y, frame_width // 2, frame_height //2)

#공 클래스 정의
class Ball:
    def __init__(self):
        self.image = load_image('ball21x21.png')
        self.image = load_image('ball41x41.png')
        self.x = random.randint(100,700)
        self.y = 599
        pass


    def update(self):
        self.frame = (self.frame + 1) % 10
        self.x += 5

    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width, 0, frame_width, frame_height, self.x,
                             self.y, frame_width // 2, frame_height //2)
def reset_world():
    #클래스 먼저 정의
    global running
    global world #월드 리스트 - 모든 객체들을 갖고 있는 리스트!
    # global grass
    # global team

    world = [] #하나도 객체가 없는 월드

    running = True

    #땅을 만들고, 월드에 추가
    grass = Grass()
    world.append(grass)

    #소년 11명을 만들고 월드에 추가
    team = [Boy() for _ in range(11)]
    world += team  #리스트니까 팀을 더함

    zombie = Zombie()
    world.append(zombie)

    
    pass


#게임 로직
def update_world():
    # grass.update() #틀을 맞추기 위해서는 그래쓰도 업데이트 해줘야함
    # for boy in team:
    #     boy.update() #소년의 상호작용을 시뮬레이션계산

    for game_object in world:
        game_object.update()


    pass


def render_world():
    #월드에 객체들을 그린다.
    clear_canvas()
    # grass.draw()
    # for boy in team:
    #     boy.draw()

    for game_object in world:
        game_object.draw()
    update_canvas()
    pass


reset_world()

while running:
    handle_events()
    update_world()
    render_world()
    delay(0.05)
     
close_canvas()
