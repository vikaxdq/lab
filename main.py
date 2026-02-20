class ConveyorBelt:
    def __init__(self,belt_id,width,length,seed_max,material):
        self.__belt_id = belt_id 
        self.__width = width
        self.__length = length
        self.seed_max = seed_max
        self.__material = material
    def display_info (self):
        return(f"Конвейер {self.__belt_id}: ширина {self.__width} мм,"
               f"длина {self.__length} м, макс. скорость {self.seed_max} м/с"
               f"производительность {self.capacity():.2f} м²/ч")
    def capacity(self):
        return(self.__width / 1000) * self.seed_max * 3600
    
   # Геттеры и сеттеры для всех атрибутов
    @property
    def belt_id(self):
        return self.__belt_id
    
    @belt_id.setter
    def belt_id(self, value):
        self.__belt_id = value
    
    @property
    def width(self):
        return self.__width
    
    @width.setter
    def width(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Ширина должна быть числом")
        if value <= 0:
            raise ValueError("Ширина должна быть положительной")
        self.__width = value
    
    @property
    def length(self):
        return self.__length
    
    @length.setter
    def length(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Длина должна быть числом")
        if value <= 0:
            raise ValueError("Длина должна быть положительной")
        self.__length = value
    
    @property
    def speed_max(self):
        return self.__speed_max
    
    @speed_max.setter
    def speed_max(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Скорость должна быть числом")
        if value <= 0:
            raise ValueError("Скорость должна быть положительной")
        if value > 10:
            raise ValueError("Скорость не может превышать 10 м/с")
        self.__speed_max = value
    
    @property
    def material(self):
        return self.__material
    
    @material.setter
    def material(self, value):
        self.__material = value
    
    
    

   
belt = ConveyorBelt ("CB-01",800,50,2.5,"Резина")

print(f"Производительность : {belt.capacity} м²/ч")

print(ConveyorBelt.display_info(belt))

belt.belt_id = "Марка ремня"

print(ConveyorBelt.display_info(belt))