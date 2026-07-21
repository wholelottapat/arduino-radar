#include <Servo.h>
Servo radarServo;
const int servoPin = 11;
const int echo = 10;
const int trig = 9;
int servoSpeed = 20;
long distance;


void setup()
{
  
  radarServo.attach(servoPin);
  pinMode(trig, OUTPUT);
  pinMode(echo, INPUT);
  Serial.begin (9600);
  
}

long getDistance()
{
  digitalWrite(trig, LOW);
    delayMicroseconds(2);

    digitalWrite(trig, HIGH);
    delayMicroseconds(10);

    digitalWrite(trig, LOW);

    long duration = pulseIn(echo, HIGH, 30000);

    if(duration == 0)
    {
        return -1;
    }

    long distance = duration * 0.034 / 2;

    return distance;
}

void loop()
{ 
  distance = getDistance();
  Serial.println(distance);

  for(int angle = 0; angle <= 180; angle++)
  {
    radarServo.write(angle);
   delay(servoSpeed);
    
   distance = getDistance();
    
    Serial.print(angle);
   Serial.print(",");
   Serial.println(distance);
  }
  
  for(int angle = 180; angle >= 0; angle--)
  {
    radarServo.write(angle);
  delay(servoSpeed);
    
    distance = getDistance();
    
    Serial.print(angle);
   Serial.print(",");
   Serial.println(distance);
  }
}