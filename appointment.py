"""
The purpose of the code is to use a class variable to track a hair salons' appointment schedule.
it will only create the appointment details, the tracking of the appointments themselves will be handled in a different file.
Author: Anders Rorstad
Date Completed: 30/11/2026
(all dates are in dd/mm/yyyy format)
File name: appointment.py
"""

class appointment:
    def __init__(self, client_name, client_phone, appt_type, day_of_week, start_time_hour):
        self.__client_name = client_name
        self.__client_phone = client_phone
        self.__appt_type = appt_type
        self.__day_of_week = day_of_week
        self.__start_time_hour = start_time_hour

    #getters
    def get_client_name(self):
        return self.__client_name
    def get_client_phone(self):
        return self.__client_phone
    def get_appt_type(self):
        return self.__appt_type
    def get_day_of_week(self):
        return self.__day_of_week
    def get_start_time_hour(self):
        return self.__start_time_hour

    #this class is to be able to access the type of appointment later
    def get_appt_type_desc(self):
        match self.__appt_type:
            case 0: desc = 'Available' 
            case 1: desc = 'Mens cut'
            case 2: desc = 'Ladies cut'
            case 3: desc = 'Mens colouring'
            case 4: desc = 'Ladies colouring'
            case _: f'{self.__appt_type} is invalid appt type'

        return desc

    def get_end_time_hour(self):
        return self.get_start_time_hour + 1 

    #setters
    def set_client_name(self, new_client_name):
        self.__client_name = new_client_name
    def set_client_phone(self, new_client_phone):
        self.__client_phone = new_client_phone
    def set_appt_type(self, new_appt_type):
        self.__appt_type = new_appt_type

    #misc methods

    def schedule(self, client_name, client_phone, appt_type):
        self.__client_name = client_name
        self.__client_phone = client_phone
        self.__appt_type = appt_type
        return self.__appt_type, self.__client_name, self.__client_phone

    def cancel(self):
        self.__client_name = ''
        self.__client_phone = ''
        self.__appt_type = 0
        return self.__client_name, self.__client_phone, self.__appt_type

    def format_record(self):
        #set variables to be more easily accessed, and return them
        name = self.__client_name
        phone_no = self.__client_phone
        appt = self.__appt_type
        week_day = self.__day_of_week
        start_time = self.get_start_time_hour
        return f'{name}, {phone_no}, {appt}, {week_day}, {start_time}'
