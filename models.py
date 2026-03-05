class Transaction:          
    def __init__(self, amount, category, date, description, ttype):
        self.__amount = amount
        self.__category = category
        self.__date = date
        self.__description = description
        self.__ttype = ttype
    

    def get_amount(self):           #getter method for amount
        return self.__amount
    
    def get_category(self):         #getter method for category
        return self.__category
    
    def get_date(self):             #getter method for date
        return self.__date
    
    def get_description(self):      #getter method for description
        return self.__description
    
    def get_ttype(self):            #getter method for ttype
        return self.__ttype
    

    def set_amount(self, amount):               #setter method for amount
        self.__amount = amount
    
    def set_category(self, category):           #setter method for category
        self.__category = category
    
    def set_date(self, date):                   #setter method for date
        self.__date = date
    
    def set_description(self, description):     #setter method for description
        self.__description = description
    
    def set_ttype(self, ttype):                 #setter method for ttype
        self.ttype = ttype
    


