#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdlib.h>
#include "servo.h"
#include "uart.h"
#include <string.h>



int main(){
    timer1_init();
    uart_init(9600);

    char buffer[10];
    uint8_t servo;
    uint16_t angle;




    while (1)
    {
        int i = 0;
        while(1)
        {
            char c = uart_recv();   // read a single byte
            if(c == '\n')           // end of line
            {
                buffer[i] = 0;      // null-terminate
                break;
            }
            buffer[i++] = c;
            if(i >= 9) i = 9;       // prevent overflow
        }
         // read a line from UART
        parse_angle(buffer, &servo, &angle);  // convert to integers
        servo_set_angle(servo, angle); 
        
    }
    

}