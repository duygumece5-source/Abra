#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <Servo.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
Servo myServo;

const int potPin = A0;
const int servoPin = D9;

void setup() {
  Serial.begin(9600);
  Serial.println("Program basladi");

  myServo.attach(servoPin);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Servo Kontrol");
}

void loop() {
  int potDeger = analogRead(potPin);
  int aci = map(potDeger, 0, 1023, 0, 180);

  myServo.write(aci);

  lcd.setCursor(0, 1);
  lcd.print("Aci: ");
  lcd.print(aci);
  lcd.print((char)223);
  lcd.print("   ");

  delay(100);
}