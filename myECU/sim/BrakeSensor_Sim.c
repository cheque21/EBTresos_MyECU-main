#include <stdio.h>

#include "Rte_BrakeSensor.h"

void BrakeSensorRunnable(void);

void Rte_Write_BrakePosition_PPort_BrakePosition(
    uint16 brakePosition)
{
    printf("BrakePosition: %u\n", (unsigned int)brakePosition);
}

int main(void)
{
    unsigned int cycle;

    for (cycle = 0u; cycle < 22u; ++cycle)
    {
        BrakeSensorRunnable();
    }

    return 0;
}
