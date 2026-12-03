
class TravelAgent:

    #properties
    def __init__(self, name, postcode):
        self.__name = name
        self.__postcode = postcode
        self.__holidays = []

    #Getters
    def getName(self):
        return self.__name

    def getPostcode(self):
        return self.__postcode

    def getHolidays(self):
        return self.__holidays

    #Setters
    def setName(self, name):
        self.__name = name

    def setPostcode(self, postcode):
        self.__postcode = postcode

    def setHolidays(self, holidays):
        self.__holidays = holidays

    #Add a holiday
    def addHoliday(self, holiday):
        self.__holidays.append(holiday)

    #String representation
    def __str__(self):
        result = self.__name + " at " + self.__postcode

        for holiday in self.__holidays:
            result += "\n" + str(holiday)

        return result
