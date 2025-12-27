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
    if answer_state=="Exit":
        missing_states=[]
        for state in states_data:
            if state not in guessed_states:
                missing_states.append(state)
        df=pandas.DataFrame(missing_states)
        df.to_csv("missing_data_set.csv")
        break    #tutor instructed to just save the missing names into a csv file
    if answer_state in states_data:
        guessed_states.append(answer_state)
        state = t.Turtle()
        state.hideturtle()
        state.penup()
        state_answer = data[data.state == answer_state]
        state.goto(state_answer.x.item(),state_answer.y.item())
        state.write(answer_state)
screen.exitonclick()
# I, with chatgpt for visual
    # if answer_state == "Exit":
    #     missing_states = []
    #
    #     for state in states_data:
    #         if state not in guessed_states:
    #             missing_states.append(state)
    #
    #     learn = t.Turtle()
    #     learn.hideturtle()
    #     learn.penup()
    #     learn.color("red")
    #
    #     for state_name in missing_states:
    #         row = data[data.state == state_name]
    #         learn.goto(row.x.item(), row.y.item())
    #         learn.write(state_name)
    #     break





#my code for visual
# while len(guessed_states)<=len(states_data):
#     for answer_state in states_data:
#         guessed_states.append(answer_state)
#         state = t.Turtle()
#         state.hideturtle()
#         state.penup()
#         state_answer = data[data.state == answer_state]
#         state.goto(state_answer.x.item(),state_answer.y.item())
#         state.write(answer_state)
# screen.exitonclick()
