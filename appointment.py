'''appointment.py'''

class Appointment:

    def __init__(self, day_of_week,  start_time_hour, client_name = '', client_phone = '', appt_type = 0) -> None:
        self.__day_of_week = day_of_week
        self.__start_time_hour =  start_time_hour
        self.__client_name = client_name
        self.__client_phone = client_phone
        self.__appt_type = appt_type

    def __str__(self):
        #shortning the names for readability
        name = self.__client_name
        fon_no = self.__client_phone
        appt_desc = self.get_appt_type_desc()
        wk_day = self.__day_of_week

        #time logic for easier readability
        strt_time = self.__start_time_hour
        end_time = strt_time + 1
        time = f'{strt_time:02d}:00 - {end_time:02d}:00'

        #i was struggling with .join() it wouldnt accept integers
        return f'{name} {fon_no} {wk_day} {time} {appt_desc}'


    #---------- logic ----------
    def schedule(self, client_name, client_phone, appt_type):
        self.__client_name = client_name
        self.__client_phone = client_phone
        self.__appt_type = appt_type
        return self.__appt_type, self.__client_name, self.__client_phone

    def cancel(self):
        self.__client_name = ''
        self.__client_phone = ''
        self.__appt_type = 0
        return  self.__client_name, self.__client_phone, self.__appt_type

    def format_record(self):
        name = self.__client_name
        fon_no = self.__client_phone
        appt = self.__appt_type
        wk_day = self.__day_of_week
        strt_time = self.__start_time_hour
        #set variables here for readability with the return formatted string
        return f'{name},{fon_no},{appt},{wk_day},{strt_time:02d}'


    #---------- getters ----------
    def get_day_of_week(self):
        return self.__day_of_week

    def get_start_time_hour(self):
        return self.__start_time_hour

    def get_appt_type(self):
        return self.__appt_type

    def get_client_name(self):
        return self.__client_name

    def get_client_phone(self):
        return self.__client_phone

    def get_appt_type_desc(self):
        #translate appointment type code to text
        match self.__appt_type:
            case 0: description = 'Available'
            case 1: description = 'Mens Cut' 
            case 2: description = 'Ladies Cut'
            case 3: description = 'Mens Colouring'
            case 4: description = 'Ladies Colouring'
            case _: description = f'ERROR: {self.__appt_type} is an invalid appointment type'

        return description

    def get_end_time_hour(self):
        return self.__start_time_hour + 1


    #---------- setters ----------

    def set_client_name(self, new_name):
        self.__client_name = new_name
        '''adding a return here makes this 
        both a setter and a getter removing 
        the need to call the getter after updating'''
        return self.__client_name

    def set_client_phone(self, new_phone):
        self.__client_phone = new_phone
        return self.__client_phone

    def set_appt_type(self, new_appt_type):
        self.__appt_type = new_appt_type
        return self.__appt_type
