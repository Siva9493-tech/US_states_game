# with open("weather_data.csv.csv") as data_file:
#     data=data_file.readlines()
#     print(data)


# import csv
# with open("weather_data.csv.csv") as data_file:
#     data=csv.reader(data_file)
#     temperatures=[]
#     for row in data:
#         if row[1]!="temp":
#             temperatures.append(int(row[1]))
#     print(temperatures)
#
# import pandas
# data=pandas.read_csv("weather_data.csv.csv")
# # print(data)


#Note:-data.temp / data[temp] are same


# print(data.temp.to_list())
# print(data.temp.max())
# print(data[data.temp==data.temp.max()])




# monday=data[data.day=="Monday"]
# print(monday.condition)
# temperature=monday.temp
# new_temp=temperature *9/5 +32#changing from celsius to fahrenheit
# print(new_temp)

#create a dataframe from scratch i.e from teh data_set

# import pandas
# data_dict={
#     "student":["siva","balaji","balu"],
#     "score":["24","45","63"]
# }
# data=pandas.DataFrame(data_dict)
# print(data)
# data.to_csv("new_data.csv")


import pandas
data=pandas.read_csv("2018_CenPark_Squirrel_data.csv")
# gray=0
# for data in data["Primary Fur Color"]:
#     if data=="Gray":
#         gray+=1
# print(gray)

gray_squirrel_count=len(data[data["Primary Fur Color"]=="Gray"])

cinnamon_squirrel_count=len(data[data["Primary Fur Color"]=="Cinnamon"])

black_squirrel_count=len(data[data["Primary Fur Color"]=="Black"])


data_dict={
    "Fur Color":["Gray","Cinnamon","Black"],
    "Values":[gray_squirrel_count,cinnamon_squirrel_count,black_squirrel_count]
}
# print(data_dict)

data_set=pandas.DataFrame(data_dict)
data_set.to_csv("squirrel_color_count.csv")




