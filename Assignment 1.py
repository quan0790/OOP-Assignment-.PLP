# Base Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged 🔋")

    def __str__(self):
        return f"{self.brand} {self.model} - {self.storage}GB, Battery: {self.battery}%"

# Derived Class (Inheritance)
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, storage, battery, camera_megapixels):
        super().__init__(brand, model, storage, battery)
        self.camera_megapixels = camera_megapixels
    
    # Polymorphism (method overriding)
    def call(self, number):
        print(f"{self.brand} {self.model} (Pro Edition) is making a video call to {number}... 🎥📞")

    def take_photo(self):
        print(f"📸 Taking a {self.camera_megapixels}MP high-resolution photo!")

# Example Usage
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 75)
phone2 = SmartphonePro("Apple", "iPhone 14 Pro", 256, 60, 48)

print(phone1)
phone1.call("0712345678")
phone1.charge()

print("\n--- Pro Phone ---")
print(phone2)
phone2.call("0798765432")  # overridden method
phone2.take_photo()
