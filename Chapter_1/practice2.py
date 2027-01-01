import numpy

numbers = numpy.array([1, 2, 3, 4, 5])

# prints numbers by adding 5 to each element of the array 
print("Numbers: ", numbers + 5)

import pyttsx3
engine = pyttsx3.init()

# Speaks the given text
engine.say("Hello, Bikesh Sir, Good Morning!")
engine.runAndWait()