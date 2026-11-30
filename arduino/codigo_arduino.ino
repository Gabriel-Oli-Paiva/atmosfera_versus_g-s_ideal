#include <Wire.h>
#include <Adafruit_BMP280.h>

Adafruit_BMP280 bmp;

void setup() {
  Serial.begin(9600);

  if (!bmp.begin(0x76))  // tente 0x77 se não funcionar
  {
    Serial.println("Sensor BMP280 nao encontrado!!");
    while (1)
      ;
  }

}

void loop() {
  float temperatura = bmp.readTemperature();
  float pressao = bmp.readPressure();

  Serial.print(temperatura, 1);
  Serial.print(",");
  Serial.println(pressao);

  delay(2000);

}

 