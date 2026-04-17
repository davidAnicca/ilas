#include <stdlib.h>
#include "stdio.h"

#define CIRCLE_SIZE 7

void DoSomething(int alpha_value)
{
    do
    {
        alpha_value += 10;
    } while (alpha_value < 69);
}

void ModifyValue(unsigned int* value)
{
    *value += 10;
}

int main()
{
    unsigned int counter = 0;

    for (size_t i = 1; i <= 5; i++)
    {
        counter += i;
    }

    DoSomething((int)counter+1);

    ModifyValue(&counter);

    ModifyValue(&counter);
    
    printf("Counter: %u\n", counter);

    char* array_of_chars = malloc(counter * sizeof(char));

    for (size_t i = 0; i < counter; i++)
    {
        array_of_chars[i] = (char)('a' + (i % CIRCLE_SIZE));
    }

    for (size_t i = 0; i < counter; i++)
    {
        printf("%c ", array_of_chars[i]);
    }

    free(array_of_chars);
}
