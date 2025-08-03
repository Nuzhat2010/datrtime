from datetime import date,time,datetime
today=date.today()
now =datetime.now()
print("today's date is",today)
print("\ncurrent date and time is",now)
import random
import time
def getRandomDate(startDate,endDate): function
    randomGenerator = random.random()
    dateFormat = '%m/%d/%y'
    startTime = time.mktime(time.strptime(startDate,dateFormat))
    endTime = time.mktime(time.strptime(endDate,dateFormat))
    randomTime = startTime + randomGenerator * (endTime - startTime)
    randmDate = time.strftime(dateFormat,time.localtime(randomTime))
    return randomDate
print("Random Date =", getRandomDate("1/1/2016","12/12/2018"))
def hotel_cost(nights):
    return 148*nights
input.
def plane_ride_cost(city):
    if "charlotte"== city:
        return 183
    elif "lampa" ==city:
        return 220
def trip_cost(city, days, spending_money)return hotel_cost(days) + plane_ride_cost(city) + spending_money
print("Cost of car rental: ",rental_car_cost(6))

print("Cost of plane ride: ",plane_ride_cost("Los Angeles"))

print("Cost of hotel room: ", hotel_cost(7))

print("Total cost of the trip:",trip_cost("Los Angeles",7,500))

print(trip_cost("Tampa",6,500))
    
