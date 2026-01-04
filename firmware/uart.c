#include <avr/io.h>
#include <avr/interrupt.h>
#include <stdlib.h>
#include <stdint.h>


void uart_init(uint16_t baud){
    uint16_t ubrr_value=((F_CPU)/(16UL*baud)-1);
    UBRR0H=(uint16_t)(ubrr_value>>8);
    UBRR0L=(uint16_t)(ubrr_value);
    UCSR0B = (1<<RXEN0);
    UCSR0C = (1<<UCSZ01)|(1<<UCSZ00);
}


uint8_t uart_recv(void){
    while (!(UCSR0A & (1<<RXC0)))
    ;
    return UDR0;
}