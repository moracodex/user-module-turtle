from turtle import Turtle, Screen

# opject
sam = Turtle()
window = Screen()

window.title("Moracodex python")
window.bgcolor("#864B4B")
window.setup(width=1000, height=1000)
  

shapes = ('مربع', 'مثلث', "دائرة",'square','circle','triangle')
def draw_circle():
    sam.showturtle()
    sam.color('black')
    sam.shape('square')
    sam.pensize(5)
    sam.circle(100)
    sam.hideturtle()
def draw_2():
    sam.showturtle()
    sam.color('red')
    sam.shape("turtle")
    sam.pensize(10)
    for _ in range(4):
        sam.forward(100)
        sam.left(90)
    sam.hideturtle()
def draw_3(): 
    sam.showturtle()
    sam.color('dark violet')
    sam.pensize(8)
    sam.shape('circle')
    for _ in range(3):
        sam.forward(200)
        sam.left(120)
    sam.hideturtle()

while True:
    choice_user = window.textinput(title='انتظر من فضلك', prompt='ما الذ تريد ان ترسمه؟دائرة,مثلث,مربع').lower()

    if choice_user in ('مربع','square'):
      draw_2()
      
    elif choice_user in ('دائرة','circle'):
        draw_circle()
    elif choice_user in ('مثلث', 'triangle'):
        draw_3()
    elif choice_user in ('خروج', 'exit'):
        break

    
window.clear()
window.bgcolor("#AED130")
sam.hideturtle()
sam.write('Enter any key to exit\n\n',align="center", font=('Arial',20,'bold')) 
sam.write('اضغط  في اي مكان للخروج\n', font=("Arial",15, "bold"),align='center')

window.exitonclick()

if choice_user == 'مربع' or choice_user == 'square':
    pass # اعمل كذا
