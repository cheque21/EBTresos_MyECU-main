#include "Rte_BrakeController.h"

void BrakeRunnable(void)
{
    uint16 brakePosition;
    Std_ReturnType result;

    result = Rte_Read_BrakePosition_RPort_BrakePosition(
        &brakePosition);

    if (result == RTE_E_OK)
    {
        if (brakePosition > 1000u)
        {
            brakePosition = 1000u;
        }

        (void)Rte_Write_BrakePosition_PPort_BrakePosition(
            brakePosition);
    }
}
