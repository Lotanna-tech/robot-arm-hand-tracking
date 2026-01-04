#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>


void timer1_init(){
    TCCR1A|=(1<<COM1A1) |(1<<COM1B1)|(1<<WGM11);
    TCCR1B|=(1<<CS11) |(1<<WGM12) |(1<<WGM13);
    DDRB |= (1<<PB1) | (1<<PB2);

    ICR1=40000;
    OCR1A=0;
    OCR1B=0;
}


void parse_angle(char *buffer, uint8_t *servo, uint16_t *angle)
{
    *servo = buffer[0] - '0';
    char *comma = strchr(buffer, ',');
    if(comma != NULL)
    {
        *angle = atoi(comma + 1);
    }

    if(*servo > 1) *servo = 1;
    if(*angle > 180) *angle = 180;
}

void servo_set_angle(uint8_t servo ,uint16_t angle){
        
    uint16_t pulse = (1000 + ((uint32_t)angle * 1000) / 180) * 2;

    if(servo==0){
        OCR1A=pulse;
    }
    else if(servo==1){
        OCR1B=pulse;

    }

}