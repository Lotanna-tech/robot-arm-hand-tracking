#ifndef SERVO_H
#define SERVO_H

void timer1_init();
void parse_angle(char *buffer, uint8_t *servo, uint16_t *angle);
void servo_set_angle(uint8_t servo ,uint16_t angle);

#endif
