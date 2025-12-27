import turtle as t
import pandas
data=pandas.read_csv("50_states.csv")

screen=t.Screen()

image="blank_states_img.gif"
screen.addshape(image)
t.shape(image)
screen.title("us_state_game")
guessed_states=[]
states_data=data.state.to_list()
while len(guessed_states)<=len(states_data):
    answer_state = screen.textinput(title=f"{len(guessed_states)}/{len(states_data)} states correct", prompt="what is the state's name?").title()
    if answer_state in states_data:
        guessed_states.append(answer_state)
        state = t.Turtle()
        state.hideturtle()
        state.penup()
        state_answer = data[data.state == answer_state]
        state.goto(state_answer.x.item(),state_answer.y.item())
        state.write(answer_state)

screen.exitonclick()
