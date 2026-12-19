#include "Rte_BrakeSensor.h"

void BrakeSensorRunnable(void)
{
    static uint16 brakePosition = 0u;

    brakePosition += 50u;

    if (brakePosition > 1000u)
    {
        brakePosition = 0u;
    }

    (void)Rte_Write_BrakePosition_PPort_BrakePosition(
        brakePosition);
}
