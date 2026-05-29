# Smart Temperature Advisor - Alternative Program

temp = float(input("Enter the temperature in °C: "))

if temp < 0:
    advice = "Freezing! Stay indoors and wear heavy clothing"

elif temp >= 0 and temp <= 15:
    advice = "Cold weather. A jacket is recommended"

elif temp >= 16 and temp <= 25:
    advice = "Pleasant weather! Great for outdoor activities"

elif temp >= 26 and temp <= 35:
    advice = "Hot weather. Stay hydrated and use sunscreen"

else:
    advice = "Extreme heat! Avoid going outside"

print("Temperature Advice:", advice)
