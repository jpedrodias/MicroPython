from machine import Pin, I2C

from ssd1306 import SSD1306_I2C

PIN_SDA = 12 # Raspberry Pi Pico 
PIN_SCL = 13 # 

i2c = I2C(scl=Pin(PIN_SCL), sda=Pin(PIN_SDA)) # i2c.scan()

# OLED Display 0.96' - size 168x64
oled = SSD1306_I2C(128, 64, i2c, 0x3c) # 60

oled.fill(0)
oled.rect(0,0,128,64,1)
oled.rect(0,0,128,20,1)
oled.text("Hello World!", 0, 0)
oled.show()
