#include "esp_timer.h"

const int IN_PIN = 27;
const int OUT_PIN = 26;

volatile int64_t last_us = 0;
volatile int64_t delta_us = 0;
volatile bool fired = false;

void IRAM_ATTR on_edge(){
  int64_t now = esp_timer_get_time();
  delta_us = now - last_us;
  last_us = now;
  fired = true;
}

void setup(){
  Serial.begin(115200);
  pinMode(IN_PIN, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(IN_PIN), on_edge, FALLING);
  ledcAttach(OUT_PIN, 100, 14);
  ledcWrite(OUT_PIN, 8192);
}

void loop(){
  if(fired){
    noInterrupts();
    int64_t d = delta_us;
    fired = false;
    interrupts();
    Serial.println((long)d);
  }
}