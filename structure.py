    def storage(self):
        return self.storage
    def processor(self):
        return self.processor

    def turn_on(self):
        self.__is_on = True
        print(self.__name, "is ON")

    def turn_off(self):
        self.__is_on = False
        print(self.__name, "is OFF")

    def update_info(self, new_name, new_price):
        self.name = new_name
        self.price = new_price

    def device_type(self):
        return "Computer"
    def __str__ (self):
        return (
            "Name: " + self.name
            + " | Type: " + self.device_type()
            + " | Price: " + str(self.price)
            + " | Storage: " + str(self.storage)+"GB"
            + " | Processor: " + str(self.processor)
        )

    @classmethod
    def get_total_computers(cls):
        return cls.total_computers

    @staticmethod
    def valid_price(price):
        return price >= 0


class Desktop(Computer):
    def device_type(self):
        return "Desktop"


class Laptop(Computer):
    def device_type(self):
        return "Laptop"

class GamingLabtop(Laptop):
    def device_type(self):
        return "Gaming Labtop"
